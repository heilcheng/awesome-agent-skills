"""Run check_submission.py on open PRs that are new or have new commits.

Started by a schedule, so it runs the default branch's code only and reads PRs through
the GitHub API. A hidden marker in the bot comment records the last commit checked.
Set DRY_RUN=1 to print what would happen without commenting or labelling.
"""
import datetime
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.github.com"
TOKEN = os.environ["GITHUB_TOKEN"]
REPO = os.environ["REPO"]
DAYS = int(os.environ.get("DAYS") or 3)
LIMIT = int(os.environ.get("LIMIT") or 25)
DRY = os.environ.get("DRY_RUN") == "1"
# PRs opened before this were already triaged by hand while the check was down.
SINCE = "2026-12-21T01:30:00Z"
LABEL = "needs-fixes"
BOT = "github-actions[bot]"
MARK = "<!-- check-submission -->"
SHA = re.compile(r"<!-- checked:([0-9a-f]{40}) -->")
CHECK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_submission.py")


def api(method, path, data=None):
    req = urllib.request.Request(API + path, method=method, data=json.dumps(data).encode() if data is not None else None, headers={
        "Authorization": f"Bearer {TOKEN}",
        "Accept": "application/vnd.github+json",
        "Content-Type": "application/json",
        "User-Agent": "check-submission",
    })
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read()
        return json.loads(body) if body else None


def pages(path):
    page = 1
    while True:
        items = api("GET", f"{path}{'&' if '?' in path else '?'}per_page=100&page={page}")
        yield from items
        if len(items) < 100:
            return
        page += 1


def candidates():
    cutoff = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")
    owner = REPO.split("/")[0]
    for pr in pages(f"/repos/{REPO}/pulls?state=open&sort=updated&direction=desc"):
        if pr["updated_at"] < cutoff:
            return
        labels = {l["name"] for l in pr["labels"]}
        if (pr["user"] or {}).get("login") == owner or pr["draft"]:
            continue
        if pr["created_at"] >= SINCE or LABEL in labels:
            yield pr["number"], pr["head"]["sha"], labels


def check(number, sha, labels):
    """Return False when this commit was already checked."""
    old = next((c for c in pages(f"/repos/{REPO}/issues/{number}/comments")
                if (c["user"] or {}).get("login") == BOT and c["body"].startswith(MARK)), None)
    seen = SHA.search(old["body"]) if old else None
    if seen and seen[1] == sha:
        return False

    with tempfile.TemporaryDirectory() as tmp:
        report, output = os.path.join(tmp, "report.md"), os.path.join(tmp, "output")
        env = dict(os.environ, PR_NUMBER=str(number), REPORT_PATH=report, GITHUB_OUTPUT=output)
        subprocess.run([sys.executable, CHECK], env=env, check=True, stdout=subprocess.DEVNULL)
        with open(report) as f:
            body = f.read().replace(MARK, f"{MARK}\n<!-- checked:{sha} -->", 1)
        with open(output) as f:
            result = f.read().strip().split("=", 1)[1]

    print(f"PR {number}: {result} ({'update' if old else 'new'} comment)")
    if DRY:
        return True
    # Label first: the comment carries the marker, so a failure before it is retried next run.
    if result == "fail" and LABEL not in labels:
        api("POST", f"/repos/{REPO}/issues/{number}/labels", {"labels": [LABEL]})
    elif result != "fail" and LABEL in labels:
        api("DELETE", f"/repos/{REPO}/issues/{number}/labels/{urllib.parse.quote(LABEL)}")
    if old:
        api("PATCH", f"/repos/{REPO}/issues/comments/{old['id']}", {"body": body})
    else:
        api("POST", f"/repos/{REPO}/issues/{number}/comments", {"body": body})
    return True


def main():
    done = failed = 0
    for number, sha, labels in list(candidates()):
        if done + failed >= LIMIT:
            print(f"Stopped at {LIMIT} PRs; the next run continues.")
            break
        try:
            done += check(number, sha, labels)
        except (urllib.error.URLError, subprocess.CalledProcessError, OSError) as e:
            failed += 1
            print(f"::error::PR {number}: {e}")
    print(f"Checked {done}, failed {failed}.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
