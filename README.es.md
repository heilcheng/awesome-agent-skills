# Agent Skill Index

[English](README.md) | [繁體中文](README.zh-TW.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md)

[![Agent Skill Index Banner](assets/banner.png)](https://agent-skill.co)

> 🌐 **[agent-skill.co](https://agent-skill.co)**: Explora el directorio en vivo

Mantenido por [Hailey Cheng (Cheng Hei Lam)](https://www.linkedin.com/in/heilcheng/) · X [@haileyhmt](https://x.com/haileyhmt) · [haileycheng@proton.me](mailto:haileycheng@proton.me)

¿Nunca has oído hablar de las "agent skills"? Estás en el lugar correcto. Esta es una lista curada por la comunidad de archivos de texto simples que enseñan a los asistentes de IA (como Claude, Copilot o Codex) cómo hacer cosas nuevas bajo demanda, sin necesidad de reentrenamiento. A diferencia de los repositorios de habilidades generados en masa, esta colección se centra en Agent Skills del mundo real creadas y utilizadas por equipos de ingeniería reales. Compatible con Claude Code, Codex, Antigravity, Gemini CLI, Cursor, GitHub Copilot, Windsurf y más.

---

## Inicio Rápido (30 segundos)

**Paso 1: Elige una skill** del directorio de abajo (o explora en [agent-skill.co](https://agent-skill.co))

**Paso 2: Cárgala en tu agente de IA:**
- Claude Code: `/skills add <github-url>`
- Claude.ai: pega la URL raw de SKILL.md en una nueva conversación
- Codex / Copilot: sigue los docs de la plataforma en [Usando Skills](#usando-skills)
- Autohand Code: usa `autohand --skill-install <skill-name>` para skills del catálogo, o copia la carpeta de la skill en `~/.autohand/skills/`

**Paso 3: Pídele a tu IA que la use.** Solo describe lo que quieres en español o inglés simple.

Eso es todo. Sin instalación. Sin configuración. Sin necesidad de programar.

---

## Tabla de Contenidos

- [¿Qué son las Agent Skills?](#qué-son-las-agent-skills)
- [Cómo encontrar Skills (Recomendado)](#cómo-encontrar-skills-recomendado)
- [Agentes Compatibles](#agentes-compatibles)
- [Directorios Oficiales de Skills](#directorios-oficiales-de-skills)
  - [Plataformas y Modelos de IA](#plataformas-y-modelos-de-ia)
  - [Nube e Infraestructura](#nube-e-infraestructura)
  - [Herramientas y Frameworks de Desarrollo](#herramientas-y-frameworks-de-desarrollo)
  - [Ecosistema de Google](#ecosistema-de-google)
  - [Negocios, Productividad y Marketing](#negocios-productividad-y-marketing)
  - [Seguridad e Inteligencia Web](#seguridad-e-inteligencia-web)
- [Skills de la Comunidad](#skills-de-la-comunidad)
- [Estándares de Calidad](#estándares-de-calidad)
- [Uso de Skills](#uso-de-skills)
- [Creación de Skills](#creación-de-skills)
- [Tutoriales y Guías Oficiales](#tutoriales-y-guías-oficiales)
- [Tendencias y Capacidades (2026)](#tendencias-y-capacidades-2026)
- [Preguntas Frecuentes](#preguntas-frecuentes)
- [Listas Awesome Relacionadas](#listas-awesome-relacionadas)
- [Contribuir](#contribuir)
- [Contacto](#contacto)
- [Cita](#cita)
- [Licencia](#licencia)

---

## ¿Qué son las Agent Skills?

Piensa en las **Agent Skills** como "guías de cómo hacerlo" para asistentes de IA. En lugar de que la IA necesite saberlo todo de antemano, las skills le permiten aprender nuevas habilidades al instante, como darle a alguien una tarjeta de receta en lugar de hacerle memorizar un libro de cocina entero.

Las skills son archivos de texto simples (llamados `SKILL.md`) que enseñan a una IA cómo realizar tareas específicas. Cuando le pides a la IA que haga algo, esta busca la skill adecuada, lee las instrucciones y se pone a trabajar.

### Cómo Funciona

Las skills se cargan en tres etapas:

1. **Explorar**: La IA ve una lista de skills disponibles (solo nombres y descripciones cortas).
2. **Cargar**: Cuando se necesita una skill, la IA lee las instrucciones completas.
3. **Usar**: La IA sigue las instrucciones y accede a cualquier archivo auxiliar.

### Por qué es importante

- **Más rápido y ligero**: La IA solo carga lo que necesita, cuando lo necesita.
- **Funciona en todas partes**: Crea una skill una vez, úsala con cualquier herramienta de IA compatible.
- **Fácil de compartir**: Las skills son solo archivos que puedes copiar, descargar o compartir en GitHub.

Las skills son **instrucciones**, no código. La IA las lee como un humano leería una guía y luego sigue los pasos.

---

## Cómo encontrar Skills (Recomendado)

### SkillsMP Marketplace

[![SkillsMP Marketplace](assets/skills-mp.png)](https://skillsmp.com)

Se recomienda utilizar el **[SkillsMP Marketplace](https://skillsmp.com)**, que indexa automáticamente todos los proyectos de Skills en GitHub y los organiza por categoría, tiempo de actualización, número de estrellas y otras etiquetas.

### skills.sh Leaderboard (de Vercel)

[![skills.sh Leaderboard](assets/skills-sh.png)](https://skills.sh)

También puedes usar **[skills.sh](https://skills.sh)** —— el leaderboard de Vercel —— para ver intuitivamente los repositorios de Skills más populares y las estadísticas de uso de Skills individuales.

### WorkBuddy Skill Atlas

Para usuarios de WorkBuddy, **[WorkBuddy Skill Atlas](https://sandbaseai.github.io/workbuddy-skill/)** indexa más de 10.000 rutas públicas `SKILL.md` con procedencia inmutable de GitHub, detección de duplicados, puntuación de compatibilidad y señales conservadoras de revisión estática. Cada ID del catálogo se puede copiar en su adaptador de código abierto para crear un paquete WorkBuddy revisable.

### Herramienta CLI npx skills

Para skills específicas, usa la herramienta de línea de comandos `npx skills` para descubrir, añadir y gestionar skills rápidamente. Para parámetros detallados, consulta [vercel-labs/skills](https://github.com/vercel-labs/skills).

```bash
npx skills find [query]            # Buscar skills relacionadas
npx skills add <owner/repo>        # Instalar skills (soporta atajos de GitHub, URL completa, ruta local)
npx skills list                    # Listar skills instaladas
npx skills check                   # Comprobar actualizaciones disponibles
npx skills update                  # Actualizar todas las skills
npx skills remove [skill-name]     # Desinstalar skills
```

---

## Agentes Compatibles

---

<!-- sync:agents:start -->
| Agente | Documentación |
|-------|---------------|
| Claude Code | [code.claude.com/docs/en/skills](https://code.claude.com/docs/en/skills) |
| Claude.ai | [support.claude.com](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Codex (OpenAI) | [developers.openai.com](https://developers.openai.com/codex/skills) |
| GitHub Copilot | [docs.github.com](https://docs.github.com/copilot/concepts/agents/about-agent-skills) |
| VS Code | [code.visualstudio.com](https://code.visualstudio.com/docs/copilot/customization/agent-skills) |
| Antigravity | [antigravity.google](https://antigravity.google/docs/skills) |
| Kiro | [kiro.dev](https://kiro.dev/docs/skills/) |
| Gemini CLI | [geminicli.com](https://geminicli.com/docs/cli/skills/) |
| Junie | [junie.jetbrains.com](https://junie.jetbrains.com/docs/agent-skills.html) |
| Autohand Code | [github.com/autohandai/code-cli](https://github.com/autohandai/code-cli) |
<!-- sync:agents:end -->

---

<!-- sync:directory:start -->
## Directorios Oficiales de Skills

### Plataformas y Modelos de IA

#### Skills de Anthropic
Skills oficiales integradas para tipos de documentos comunes y flujos de trabajo creativos.
- [anthropics/docx](https://github.com/anthropics/skills/tree/main/skills/docx) - Create, edit, and analyze Word documents
- [anthropics/doc-coauthoring](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring) - Collaborative document editing and co-authoring
- [anthropics/pptx](https://github.com/anthropics/skills/tree/main/skills/pptx) - Create, edit, and analyze PowerPoint presentations
- [anthropics/xlsx](https://github.com/anthropics/skills/tree/main/skills/xlsx) - Crear, editar y analizar hojas de cálculo Excel
- [anthropics/pdf](https://github.com/anthropics/skills/tree/main/skills/pdf) - Extract text, create PDFs, and handle forms
- [anthropics/algorithmic-art](https://github.com/anthropics/skills/tree/main/skills/algorithmic-art) - Create generative art using p5.js with seeded randomness
- [anthropics/canvas-design](https://github.com/anthropics/skills/tree/main/skills/canvas-design) - Design visual art in PNG and PDF formats
- [anthropics/frontend-design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) - Frontend design and UI/UX development tools
- [anthropics/slack-gif-creator](https://github.com/anthropics/skills/tree/main/skills/slack-gif-creator) - Create animated GIFs optimized for Slack size constraints
- [anthropics/theme-factory](https://github.com/anthropics/skills/tree/main/skills/theme-factory) - Style artifacts with professional themes or generate custom themes
- [anthropics/web-artifacts-builder](https://github.com/anthropics/skills/tree/main/skills/web-artifacts-builder) - Build complex claude.ai HTML artifacts with React and Tailwind
- [anthropics/mcp-builder](https://github.com/anthropics/skills/tree/main/skills/mcp-builder) - Create MCP servers to integrate external APIs and services
- [anthropics/webapp-testing](https://github.com/anthropics/skills/tree/main/skills/webapp-testing) - Test local web applications using Playwright
- [anthropics/brand-guidelines](https://github.com/anthropics/skills/tree/main/skills/brand-guidelines) - Apply Anthropic's brand colors and typography to artifacts
- [anthropics/internal-comms](https://github.com/anthropics/skills/tree/main/skills/internal-comms) - Write status reports, newsletters, and FAQs
- [anthropics/skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) - Guide for creating skills that extend Claude's capabilities
- [anthropics/template](https://github.com/anthropics/skills/tree/main/template) - Basic template for creating new skills

#### Skills de OpenAI (Codex)
Skills oficiales seleccionadas del catálogo de OpenAI.
- [openai/cloudflare-deploy](https://github.com/openai/skills/tree/main/skills/.curated/cloudflare-deploy) - Deploy apps to Cloudflare using Workers and Pages
- [openai/develop-web-game](https://github.com/openai/skills) - Build and test web games iteratively using Playwright
- [openai/doc](https://github.com/openai/skills) - Read, create, and edit .docx documents with formatting
- [openai/gh-address-comments](https://github.com/openai/skills/tree/main/skills/.curated/gh-address-comments) - Address review and issue comments on open GitHub PRs via CLI
- [openai/gh-fix-ci](https://github.com/openai/skills/tree/main/skills/.curated/gh-fix-ci) - Debug and fix failing GitHub Actions PR checks
- [openai/imagegen](https://github.com/openai/skills/tree/main/skills/.system/imagegen) - Generar imágenes con OpenAI Image API
- [openai/jupyter-notebook](https://github.com/openai/skills/tree/main/skills/.curated/jupyter-notebook) - Create clean, reproducible Jupyter notebooks
- [openai/linear](https://github.com/openai/skills/tree/main/skills/.curated/linear) - Manage issues, projects, and team workflows in Linear
- [openai/netlify-deploy](https://github.com/openai/skills/tree/main/skills/.curated/netlify-deploy) - Automate Netlify deployments with CLI support
- [openai/notion-knowledge-capture](https://github.com/openai/skills/tree/main/skills/.curated/notion-knowledge-capture) - Convert conversations into structured Notion wiki entries
- [openai/pdf](https://github.com/openai/skills/tree/main/skills/.curated/pdf) - Read, create, and review PDFs with layout integrity
- [openai/playwright](https://github.com/openai/skills/tree/main/skills/.curated/playwright) - Automate real browser interactions for navigation and forms
- [openai/sora](https://github.com/openai/skills) - Generate, remix, and manage short video clips via Sora API
- [openai/speech](https://github.com/openai/skills/tree/main/skills/.curated/speech) - Generate spoken audio from text using OpenAI's API
- [openai/spreadsheet](https://github.com/openai/skills) - Create, edit, analyze, and visualize spreadsheets
- [openai/figma](https://github.com/openai/skills/tree/main/skills/.curated/figma) - Use the Figma MCP server to fetch design context
- [openai/figma-implement-design](https://github.com/openai/skills/tree/main/skills/.curated/figma-implement-design) - Traducir diseños de Figma a código de producción
- [openai/frontend-skill](https://github.com/openai/skills) - Create visually strong landing pages and web apps

#### Skills de Google Gemini
Instalar desde [google-gemini/gemini-api-dev](https://github.com/google-gemini/gemini-skills/tree/main/skills/gemini-api-dev).
- [google-gemini/gemini-api-dev](https://github.com/google-gemini/gemini-skills/tree/main/skills/gemini-api-dev) - Mejores prácticas para apps con Gemini
- [google-gemini/vertex-ai-api-dev](https://github.com/google-gemini/gemini-skills) - Developing Gemini apps on Google Cloud Vertex AI
- [google-gemini/gemini-live-api-dev](https://github.com/google-gemini/gemini-skills/tree/main/skills/gemini-live-api-dev) - Building real-time bidirectional streaming apps
- [google-gemini/gemini-interactions-api](https://github.com/google-gemini/gemini-skills) - Text, chat, streaming, and image generation

#### Skills de Hugging Face
Skills oficiales para flujos de trabajo de machine learning.
- [huggingface/hf-cli](https://github.com/huggingface/skills/tree/main/skills/hf-cli) - HF CLI tool for Hub operations
- [huggingface/hugging-face-datasets](https://github.com/huggingface/skills/tree/main/skills/huggingface-datasets) - Create and manage datasets with SQL querying
- [huggingface/hugging-face-model-trainer](https://github.com/huggingface/skills) - Train models with TRL: SFT, DPO, GRPO
- [huggingface/transformers.js](https://github.com/huggingface/skills/tree/main/skills/transformers-js) - Run ML models in the browser with Transformers.js

#### Skills de Replicate
- [replicate/replicate](https://github.com/replicate/skills) - Discover and run AI models via API

#### Skills de fal.ai
- [fal-ai-community/fal-generate](https://github.com/fal-ai-community/skills) - Generate images and videos using fal.ai
- [fal-ai-community/fal-realtime](https://github.com/fal-ai-community/skills) - Real-time and streaming AI image generation
- [fal-ai-community/fal-upscale](https://github.com/fal-ai-community/skills) - Upscale and enhance image resolution

#### Skills de MiniMax
- [MiniMax-AI/frontend-dev](https://github.com/MiniMax-AI/skills/tree/main/skills/frontend-dev) - Frontend with animations and AI media via MiniMax
- [MiniMax-AI/minimax-pdf](https://github.com/MiniMax-AI/skills/tree/main/skills/minimax-pdf) - Generate, fill, and reformat PDFs

#### Skills de Bria AI
- [Bria-AI/bria-ai](https://github.com/Bria-AI/bria-skill/tree/main/skills/bria-ai) - AI image generation, editing, and background removal API
- [Bria-AI/remove-background](https://github.com/Bria-AI/bria-skill/tree/main/skills/remove-background) - Remove image backgrounds for transparent PNGs and cutouts
- [Bria-AI/video-remove-background](https://github.com/Bria-AI/bria-skill/tree/main/skills/video-remove-background) - Remove video backgrounds for transparent, alpha-channel clips
- [Bria-AI/vgl](https://github.com/Bria-AI/bria-skill/tree/main/skills/vgl) - Structured JSON control over AI image generation (FIBO)
- [Bria-AI/image-utils](https://github.com/Bria-AI/bria-skill/tree/main/skills/image-utils) - Resize, crop, composite, and convert images with Pillow

### Nube e Infraestructura

#### Skills de Cloudflare
- [cloudflare/agents-sdk](https://github.com/cloudflare/skills/tree/main/skills/agents-sdk) - Build stateful AI agents with scheduling, RPC, and MCP servers
- [cloudflare/building-ai-agent-on-cloudflare](https://github.com/cloudflare/skills) - Build AI agents with state and WebSockets on Cloudflare
- [cloudflare/building-mcp-server-on-cloudflare](https://github.com/cloudflare/skills) - Build remote MCP servers with tools and OAuth
- [cloudflare/durable-objects](https://github.com/cloudflare/skills/tree/main/skills/durable-objects) - Stateful coordination with RPC, SQLite, and WebSockets
- [cloudflare/web-perf](https://github.com/cloudflare/skills/tree/main/skills/web-perf) - Audit Core Web Vitals and render-blocking resources
- [cloudflare/wrangler](https://github.com/cloudflare/skills/tree/main/skills/wrangler) - Deploy and manage Workers, KV, R2, D1, Vectorize, Queues, Workflows

#### Skills de Netlify
- [netlify/netlify-functions](https://github.com/netlify/context-and-tools/tree/main/skills/netlify-functions) - Build serverless API endpoints and background tasks
- [netlify/netlify-edge-functions](https://github.com/netlify/context-and-tools/tree/main/skills/netlify-edge-functions) - Low-latency edge middleware and geolocation logic
- [netlify/netlify-blobs](https://github.com/netlify/context-and-tools/tree/main/skills/netlify-blobs) - Key-value object storage for files and data
- [netlify/netlify-db](https://github.com/netlify/context-and-tools/tree/main/skills/netlify-database) - Managed Postgres with deploy preview branching
- [netlify/netlify-deploy](https://github.com/netlify/context-and-tools/tree/main/skills/netlify-deploy) - Automated deployment workflow for Netlify sites
- [netlify/netlify-ai-gateway](https://github.com/netlify/context-and-tools/tree/main/skills/netlify-ai-gateway) - Access AI models via unified gateway endpoint

#### Skills de Vercel
- [vercel-labs/react-best-practices](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices) - React best practices and patterns
- [vercel-labs/web-design-guidelines](https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines) - Web design guidelines and standards
- [vercel-labs/next-best-practices](https://github.com/vercel-labs/agent-skills) - Next.js best practices and recommended patterns
- [vercel-labs/next-cache-components](https://github.com/vercel-labs/agent-skills) - Caching strategies and cache-aware components in Next.js
- [vercel-labs/react-native-skills](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-native-skills) - React Native best practices and performance guidelines

#### Skills de HashiCorp (Terraform)
- [hashicorp/new-terraform-provider](https://github.com/hashicorp/agent-skills/tree/main/plugins/terraform/skills/new-terraform-provider) - Scaffold a new Terraform provider project using the Plugin Framework
- [hashicorp/provider-resources](https://github.com/hashicorp/agent-skills/tree/main/plugins/terraform/skills/provider-resources) - Implement Terraform Provider resources and data sources
- [hashicorp/provider-test-patterns](https://github.com/hashicorp/agent-skills/tree/main/plugins/terraform/skills/provider-test-patterns) - Acceptance test patterns for Terraform providers
- [hashicorp/refactor-module](https://github.com/hashicorp/agent-skills/tree/main/plugins/terraform/skills/refactor-module) - Transform monolithic Terraform configurations into reusable modules
- [hashicorp/terraform-style-guide](https://github.com/hashicorp/agent-skills/tree/main/plugins/terraform/skills/terraform-style-guide) - Generate Terraform HCL code following HashiCorp's official style conventions
- [hashicorp/terraform-stacks](https://github.com/hashicorp/agent-skills/tree/main/plugins/terraform/skills/terraform-stacks) - Manage infrastructure across multiple environments, regions, and cloud accounts

#### Skills de Neon
- [neondatabase/neon-postgres](https://github.com/neondatabase/agent-skills/tree/main/skills/neon-postgres) - Best practices for Neon Serverless Postgres
- [neondatabase/claimable-postgres](https://github.com/neondatabase/mcp-server-neon/tree/main/.agents/skills/claimable-postgres) - Claimable Postgres database provisioning with Neon
- [neondatabase/neon-postgres-egress-optimizer](https://github.com/neondatabase/agent-skills/tree/main/skills/neon-postgres-egress-optimizer) - Optimize Neon Postgres egress and data transfer

#### Skills de ClickHouse
- [clickhouse/clickhouse-best-practices](https://github.com/ClickHouse/agent-skills/tree/main/skills/clickhouse-best-practices) - Best practices for working with ClickHouse

#### Skills de Supabase
- [supabase/postgres-best-practices](https://github.com/supabase/agent-skills/tree/main/skills/supabase-postgres-best-practices) - PostgreSQL best practices for Supabase

#### Skills de Tinybird
- [tinybirdco/tinybird-best-practices](https://github.com/tinybirdco/tinybird-agent-skills/tree/main/skills/tinybird-best-practices) - Tinybird project guidelines for datasources, pipes, endpoints, and SQL
- [tinybirdco/tinybird-cli-guidelines](https://github.com/tinybirdco/tinybird-agent-skills/tree/main/skills/tinybird-cli-guidelines) - Tinybird CLI usage guidelines and commands
- [tinybirdco/tinybird-typescript-sdk-guidelines](https://github.com/tinybirdco/tinybird-agent-skills/tree/main/skills/tinybird-typescript-sdk-guidelines) - Tinybird TypeScript SDK usage guidelines

---

### Herramientas y Frameworks de Desarrollo

#### Skills de VoltAgent
- [voltagent/create-voltagent](https://github.com/VoltAgent/skills/tree/main/skills/create-voltagent) - Project setup guide with CLI and manual steps
- [voltagent/voltagent-best-practices](https://github.com/VoltAgent/skills/tree/main/skills/voltagent-best-practices) - Architecture and usage patterns for agents, workflows, memory, and servers
- [voltagent/voltagent-core-reference](https://github.com/VoltAgent/skills/tree/main/skills/voltagent-core-reference) - Reference for the VoltAgent class options and lifecycle methods
- [voltagent/voltagent-docs-bundle](https://github.com/VoltAgent/skills/tree/main/skills/voltagent-docs-bundle) - Lookup embedded docs from @voltagent/core for version-matched documentation

#### Skills de CallStack
- [callstackincubator/react-native-best-practices](https://github.com/callstackincubator/agent-skills/tree/main/skills/react-native-best-practices) - Performance optimization for React Native apps
- [callstackincubator/github](https://github.com/callstackincubator/agent-skills) - GitHub workflow patterns for PRs, code review, branching
- [callstackincubator/upgrading-react-native](https://github.com/callstackincubator/agent-skills/tree/main/skills/upgrading-react-native) - React Native upgrade workflow: templates, dependencies, and pitfalls

#### Skills de Expo
- [expo/building-native-ui](https://github.com/expo/skills/tree/main/plugins/expo/skills/expo-native-ui) - Build apps with Expo Router, styling, components, and animations
- [expo/expo-api-routes](https://github.com/expo/skills/tree/main/plugins/expo/skills/expo-router) - Create API routes in Expo Router with EAS Hosting
- [expo/expo-deployment](https://github.com/expo/skills/tree/main/plugins/expo/skills/eas-hosting) - Deploy Expo apps to production
- [expo/upgrading-expo](https://github.com/expo/skills/tree/main/plugins/expo/skills/expo-upgrade) - Upgrade Expo SDK versions
- [expo/use-dom](https://github.com/expo/skills/tree/main/plugins/expo/skills/expo-dom) - Run web code in a webview on native using DOM components

#### Skills de Remotion
- [remotion-dev/remotion](https://github.com/remotion-dev/skills) - Programmatic video creation with React

#### Skills de DuckDB
- [duckdb/attach-db](https://github.com/duckdb/duckdb-skills/tree/main/skills/attach-db) - Attach a DuckDB database file for interactive querying
- [duckdb/query](https://github.com/duckdb/duckdb-skills/tree/main/skills/query) - Run SQL queries against attached databases or ad-hoc files
- [duckdb/duckdb-docs](https://github.com/duckdb/duckdb-skills/tree/main/skills/duckdb-docs) - Search DuckDB and DuckLake documentation

#### Skills de GSAP (GreenSock)
- [greensock/gsap-core](https://github.com/greensock/gsap-skills/tree/main/skills/gsap-core) - Core API: gsap.to(), from(), fromTo(), easing, duration, stagger
- [greensock/gsap-scrolltrigger](https://github.com/greensock/gsap-skills/tree/main/skills/gsap-scrolltrigger) - ScrollTrigger for scroll-linked animations and pinning
- [greensock/gsap-react](https://github.com/greensock/gsap-skills/tree/main/skills/gsap-react) - React integration with useGSAP hook and SSR patterns

#### Skills de Markstream

Instalar desde [Simon-He95/markstream-vue](https://github.com/Simon-He95/markstream-vue/tree/main/.agents/skills).

| Skill | Descripción |
|-------|-------------|
| [markstream-angular](https://github.com/Simon-He95/markstream-vue/tree/main/.agents/skills/markstream-angular) | Integrate streaming Markdown into Angular apps |
| [markstream-custom-components](https://github.com/Simon-He95/markstream-vue/tree/main/.agents/skills/markstream-custom-components) | Add scoped renderer overrides and trusted custom tags |
| [markstream-install](https://github.com/Simon-He95/markstream-vue/tree/main/.agents/skills/markstream-install) | Choose and install the correct framework package and peers |
| [markstream-migration](https://github.com/Simon-He95/markstream-vue/tree/main/.agents/skills/markstream-migration) | Migrate existing Markdown renderers while preserving behavior |
| [markstream-nuxt](https://github.com/Simon-He95/markstream-vue/tree/main/.agents/skills/markstream-nuxt) | Configure SSR-safe streaming Markdown in Nuxt 3 and Nuxt 4 |
| [markstream-react](https://github.com/Simon-He95/markstream-vue/tree/main/.agents/skills/markstream-react) | Integrate streaming Markdown into React and Next.js apps |
| [markstream-svelte](https://github.com/Simon-He95/markstream-vue/tree/main/.agents/skills/markstream-svelte) | Integrate streaming Markdown into Svelte 5 apps |
| [markstream-vue](https://github.com/Simon-He95/markstream-vue/tree/main/.agents/skills/markstream-vue) | Integrate streaming Markdown into Vue 3 apps |
| [markstream-vue2](https://github.com/Simon-He95/markstream-vue/tree/main/.agents/skills/markstream-vue2) | Integrate streaming Markdown into Vue 2.6 and Vue 2.7 apps |
| [markstream-vue2-cli](https://github.com/Simon-He95/markstream-vue/tree/main/.agents/skills/markstream-vue2-cli) | Configure Vue CLI and Webpack 4-compatible Vue 2 rendering |
| [markstream-vue2-vite](https://github.com/Simon-He95/markstream-vue/tree/main/.agents/skills/markstream-vue2-vite) | Configure Vue 2 and Vite worker imports and CSS |

#### Skills de WordPress
- [WordPress/wp-block-development](https://github.com/WordPress/agent-skills/tree/trunk/skills/wp-block-development) - Gutenberg blocks: block.json, attributes, rendering
- [WordPress/wp-plugin-development](https://github.com/WordPress/agent-skills/tree/trunk/skills/wp-plugin-development) - Plugin architecture, hooks, settings API, security
- [WordPress/wp-playground](https://github.com/WordPress/agent-skills/tree/trunk/skills/wp-playground) - WordPress Playground for instant local environments

#### Skills de Figma
- [figma/figma-implement-design](https://github.com/openai/skills/tree/main/skills/.curated/figma-implement-design) - Translate Figma designs into production-ready code with 1:1 fidelity
- [figma/figma-generate-library](https://github.com/figma/mcp-server-guide/tree/main/skills/figma-generate-library) - Build or update a design system library in Figma from a codebase
- [figma/figma-use](https://github.com/figma/mcp-server-guide/tree/main/skills/figma-use) - Run Figma Plugin API scripts for canvas writes and inspections

---

#### Skills de Ivy
- [Ivy Tendril](https://github.com/Ivy-Interactive/Ivy-Tendril) - Open-source agentic software factory with an amazing UI that handles parallel Git worktrees for you, complete with programmatic verifications and fast review loops.

### Ecosistema de Google

#### Skills de Google Labs (Stitch)
- [google-labs-code/design-md](https://github.com/google-labs-code/stitch-skills/tree/main/plugins/stitch-utilities/skills/design-md) - Create and manage DESIGN.md files
- [google-labs-code/enhance-prompt](https://github.com/google-labs-code/stitch-skills/tree/main/plugins/stitch-utilities/skills/enhance-prompt) - Improve prompts with design specs and UI/UX vocabulary
- [google-labs-code/react-components](https://github.com/google-labs-code/stitch-skills/tree/main/plugins/stitch-build/skills/react-components) - Stitch to React components conversion
- [google-labs-code/shadcn-ui](https://github.com/google-labs-code/stitch-skills/tree/main/plugins/stitch-build/skills/shadcn-ui) - Build UI components with shadcn/ui
- [google-labs-code/stitch-loop](https://github.com/google-labs-code/stitch-skills/tree/main/plugins/stitch-utilities/skills/stitch-loop) - Iterative design-to-code feedback loop

#### Skills de Google Workspace CLI
- [googleworkspace/gws-drive](https://github.com/googleworkspace/cli/tree/main/skills/gws-drive) - Manage Google Drive files, folders, and shared drives
- [googleworkspace/gws-sheets](https://github.com/googleworkspace/cli/tree/main/skills/gws-sheets) - Read and write Google Sheets spreadsheets
- [googleworkspace/gws-gmail](https://github.com/googleworkspace/cli/tree/main/skills/gws-gmail) - Send, read, and manage Gmail email
- [googleworkspace/gws-calendar](https://github.com/googleworkspace/cli/tree/main/skills/gws-calendar) - Manage Google Calendar calendars and events
- [googleworkspace/gws-workflow](https://github.com/googleworkspace/cli/tree/main/skills/gws-workflow) - Cross-service Google Workspace productivity workflows

---

### Negocios, Productividad y Marketing

#### Skills de Stripe
- [stripe/stripe-best-practices](https://github.com/stripe/ai/tree/main/skills/stripe-best-practices) - Best practices for building Stripe integrations
- [stripe/upgrade-stripe](https://github.com/stripe/ai/tree/main/skills/upgrade-stripe) - Upgrade Stripe SDK and API versions

#### Skills de Courier
- [trycourier/courier-skills](https://github.com/trycourier/courier-skills) - Multi-channel notifications via email, SMS, push, and chat

#### Skills de Typefully
- [typefully/typefully](https://github.com/typefully/agent-skills/tree/main/skills/typefully) - Create, schedule, and publish social media content

#### Skills de SocialClaw
- [ndesv21/socialclaw](https://github.com/ndesv21/socialclaw) - Schedule and publish social media posts across 13 platforms (X, LinkedIn, Instagram, Facebook Pages, TikTok, Discord, Telegram, YouTube, Reddit, WordPress, Pinterest) via a single workspace API key.

#### Skills de Surendran B
- [surendranb/writing-skills](https://github.com/surendranb/writing-skills) - 15 writing-style skills: 8 measurable frameworks (plain language, ASD-STE100, AP journalism, GOV.UK, business BLUF) and 7 character voices, each with a verify checklist

#### Skills de Composio
- [composiohq/composio](https://github.com/composio-community/skills/tree/main/skills/composio) - Connect AI agents to 1000+ external apps with managed authentication

#### Skills de Authsome
- [agentrhq/authsome](https://github.com/agentrhq/authsome) - Local OAuth2 and API-key credential broker for AI agents. Login once via browser PKCE or device code, encrypted vault at ~/.authsome, local proxy injects credentials at request time. 30+ providers preconfigured.

#### Skills de Firmable
- [Firmable/firmable-mcp-gtm-skills](https://github.com/Firmable/firmable-mcp-gtm-skills) - 22 GTM skills for Claude Code and other MCP clients built on the Firmable MCP: account briefs, lookalikes, CRM checks and market sizing

#### Skills de Notion
- [makenotion/knowledge-capture](https://github.com/makenotion/cursor-notion-plugin/tree/main/skills/knowledge-capture) - Transform conversations into structured Notion documentation
- [makenotion/meeting-intelligence](https://github.com/makenotion/cursor-notion-plugin/tree/main/skills/meeting-intelligence) - Prepare meeting materials by gathering Notion context
- [makenotion/spec-to-implementation](https://github.com/makenotion/cursor-notion-plugin/tree/main/skills/spec-to-implementation) - Turn tech specs into concrete Notion tasks

#### Skills de Resend
- [resend/resend](https://github.com/resend/resend-skills/tree/main/skills/resend) - Send and manage emails via the Resend API
- [resend/react-email](https://github.com/resend/resend-skills/tree/main/skills/react-email) - Build emails with React Email components
- [resend/email-best-practices](https://github.com/resend/resend-skills/tree/main/skills/email-best-practices) - Email deliverability and design best practices

#### Skills de Sanity
Instalar desde [sanity-io/agent-toolkit](https://github.com/sanity-io/agent-toolkit).
- [sanity-io/sanity-best-practices](https://github.com/sanity-io/agent-toolkit/tree/main/skills/sanity-best-practices) - Best practices for Sanity Studio and content workflows
- [sanity-io/content-modeling-best-practices](https://github.com/sanity-io/agent-toolkit/tree/main/skills/content-modeling-best-practices) - Guidelines for designing scalable content models in Sanity
- [sanity-io/seo-aeo-best-practices](https://github.com/sanity-io/agent-toolkit/tree/main/skills/seo-aeo-best-practices) - SEO and answer engine optimization patterns

#### Skills de Better Auth
- [better-auth/best-practices](https://github.com/better-auth/skills/tree/main/better-auth/best-practices) - Best practices for Better Auth integration
- [better-auth/create-auth](https://github.com/better-auth/skills/tree/main/better-auth/create-auth) - Create authentication setup with Better Auth
- [better-auth/twoFactor](https://github.com/better-auth/skills/tree/main/better-auth/twoFactor) - Two-factor authentication with Better Auth
- [better-auth/explain-error](https://github.com/better-auth/skills) - Explain Better Auth error messages

#### Skills de NotFair
Skills de código abierto de SEO, GEO y publicidad de pago para marketing. Obtienen datos en vivo mediante los MCP de Google Ads, Meta Ads, Google Search Console y Google Analytics (GA4), así que las auditorías se basan en cifras reales y no en suposiciones.
- [nowork-studio/seo](https://github.com/nowork-studio/NotFair/tree/main/seo) - SEO and GEO: site analysis, keyword research, meta tags, schema markup, and content writing
- [nowork-studio/google-ads](https://github.com/nowork-studio/NotFair/tree/main/google-ads) - Google Ads audits: wasted-spend detection, search-term cleanup, keyword and bid management
- [nowork-studio/meta-ads](https://github.com/nowork-studio/NotFair/tree/main/meta-ads) - Meta (Facebook + Instagram) Ads: ROAS analysis, creative-fatigue and audience-overlap diagnosis

#### Skills de HumanPen
- [humanpen/humanpen-skill](https://github.com/humanpen/humanpen-skill) - Rewrites .docx/.pptx documents to read as human-written and lower AI-detection scores

#### Skills de gestión de producto de Product on Purpose
- [product-on-purpose/pm-skills](https://github.com/product-on-purpose/pm-skills) - 68 product management skills covering discovery, definition, delivery, and iteration, with 6 sub-agents and 12 workflows

#### Skills de SuperCLI
- [javimosch/supercli](https://github.com/javimosch/supercli) - Universal CLI router with 4,795+ agent skills (`SKILL.md`). Agents discover CLI tools by intent via `sc skills search`, inspect schemas via `sc inspect`, and execute with deterministic JSON output. Each plugin ships with its own `skills/quickstart/SKILL.md` — instant agent onboarding for 7,000+ CLI tools.

<details>
<summary><strong>Skills de marketing de Corey Haines</strong></summary>

Skills completas de marketing SaaS de [Corey Haines](https://github.com/coreyhaines31).
- [coreyhaines31/ai-seo](https://github.com/coreyhaines31/marketingskills/tree/main/skills/ai-seo) - Optimize content for AI-generated answers
- [coreyhaines31/copywriting](https://github.com/coreyhaines31/marketingskills/tree/main/skills/copywriting) - Write marketing copy for landing pages and ads
- [coreyhaines31/email-sequence](https://github.com/coreyhaines31/marketingskills) - Build email sequences and drip campaigns
- [coreyhaines31/page-cro](https://github.com/coreyhaines31/marketingskills) - Improve conversion rates on marketing pages
- [coreyhaines31/pricing-strategy](https://github.com/coreyhaines31/marketingskills/tree/main/skills/pricing) - Define pricing and packaging for SaaS
- [coreyhaines31/social-content](https://github.com/coreyhaines31/marketingskills/tree/main/skills/social) - Create and schedule social media content
</details>

<details>
<summary><strong>Skills de gestión de producto de Dean Peters</strong></summary>

46 skills de gestión de producto probadas en la práctica, de [Dean Peters](https://github.com/deanpeters).
- [deanpeters/epic-hypothesis](https://github.com/deanpeters/Product-Manager-Skills/tree/main/skills/epic-hypothesis) - Turn initiatives into testable hypotheses
- [deanpeters/opportunity-solution-tree](https://github.com/deanpeters/Product-Manager-Skills/tree/main/skills/opportunity-solution-tree) - Generate solution trees based on Teresa Torres' method
- [deanpeters/prd-development](https://github.com/deanpeters/Product-Manager-Skills/tree/main/skills/prd-development) - Structured PRD process: problem to metrics
- [deanpeters/roadmap-planning](https://github.com/deanpeters/Product-Manager-Skills/tree/main/skills/roadmap-planning) - Strategic roadmap process and communication
</details>

<details>
<summary><strong>Skills de gestión de producto de Pawel Huryn</strong></summary>

65 skills de gestión de producto de [Paweł Huryn](https://github.com/phuryn), creador de The Product Compass.
- [phuryn/create-prd](https://github.com/phuryn/pm-skills/tree/main/pm-execution/skills/create-prd) - Create a PRD with 8-section template
- [phuryn/product-strategy](https://github.com/phuryn/pm-skills/tree/main/pm-product-strategy/skills/product-strategy) - Create product strategy using the Canvas
- [phuryn/user-personas](https://github.com/phuryn/pm-skills/tree/main/pm-market-research/skills/user-personas) - Create user personas with JTBD, pains, and gains
- [phuryn/market-sizing](https://github.com/phuryn/pm-skills/tree/main/pm-market-research/skills/market-sizing) - Estimate TAM, SAM, SOM with top-down and bottom-up
- [phuryn/pm-skills](https://github.com/phuryn/pm-skills) - Full collection: advanced product management frameworks, OKRs, and strategy skills
</details>

<details>
<summary><strong>Skills de Garry Tan (gstack)</strong></summary>

28 skills de liderazgo de ingeniería de [Garry Tan](https://github.com/garrytan).
- [garrytan/office-hours](https://github.com/garrytan/gstack/tree/main/office-hours) - YC Office Hours: reframing product before code
- [garrytan/plan-ceo-review](https://github.com/garrytan/gstack/tree/main/plan-ceo-review) - CEO/Founder plan review modes
- [garrytan/design-review](https://github.com/garrytan/gstack/tree/main/design-review) - Visual audit and atomic fixes with screenshots
- [garrytan/qa](https://github.com/garrytan/gstack/tree/main/qa) - QA Lead: find bugs and generate regression tests
- [garrytan/ship](https://github.com/garrytan/gstack/tree/main/ship) - Release Engineer: sync, test, audit, and push
- [garrytan/gstack](https://github.com/garrytan/gstack) - Full gstack collection: YC founder stack for planning, review, QA, and shipping
</details>

---

### Seguridad e Inteligencia Web

#### Skills de Trail of Bits
- [trailofbits/audit-context-building](https://github.com/trailofbits/skills/tree/main/plugins/audit-context-building/skills/audit-context-building) - Deep architectural context via granular code analysis
- [trailofbits/building-secure-contracts](https://github.com/trailofbits/skills) - Smart contract security toolkit for 6 blockchains
- [trailofbits/modern-python](https://github.com/trailofbits/skills/tree/main/plugins/modern-python/skills/modern-python) - Modern Python tooling with uv, ruff, and pytest
- [trailofbits/static-analysis](https://github.com/trailofbits/skills) - Static analysis toolkit with CodeQL and Semgrep

#### Skills de Sentry
- [getsentry/agents-md](https://github.com/getsentry/skills/tree/main/skills/agents-md) - Generate and manage AGENTS.md files
- [getsentry/code-review](https://github.com/getsentry/skills/tree/main/skills/code-review) - Perform structured code reviews
- [getsentry/find-bugs](https://github.com/getsentry/skills/tree/main/skills/find-bugs) - Find and identify bugs in code
- [getsentry/skills](https://github.com/getsentry/skills) - Full collection: debug errors, performance issues, and traces with Sentry

#### Skills de Firecrawl
- [firecrawl/firecrawl](https://github.com/firecrawl/skills/tree/main/skills/core/firecrawl) - Search, scrape, crawl, map, and interact with the web from the Firecrawl CLI
- [firecrawl/firecrawl-search](https://github.com/firecrawl/skills/tree/main/skills/core/firecrawl-search) - Search the web and get page excerpts or full-page content
- [firecrawl/firecrawl-scrape](https://github.com/firecrawl/skills/tree/main/skills/core/firecrawl-scrape) - Scrape a known URL into Markdown or schema-based JSON
- [firecrawl/firecrawl-interact](https://github.com/firecrawl/skills/tree/main/skills/core/firecrawl-interact) - Click, fill forms, and paginate on a scraped page in a live browser
- [firecrawl/firecrawl-agent](https://github.com/firecrawl/skills/tree/main/skills/core/firecrawl-agent) - Navigate websites autonomously and extract structured data across pages
- [firecrawl/firecrawl-alexandria](https://github.com/firecrawl/skills/tree/main/skills/core/firecrawl-alexandria) - Get structured data from Firecrawl Alexandria workflows, data APIs, and indexes
- [firecrawl/firecrawl-deep-research](https://github.com/firecrawl/skills/tree/main/skills/workflows/firecrawl-deep-research) - Write a cited research report from multiple web sources
- [firecrawl/firecrawl-seo-audit](https://github.com/firecrawl/skills/tree/main/skills/workflows/firecrawl-seo-audit) - Audit a site's titles, meta tags, headings, and internal links for SEO issues
- [firecrawl/firecrawl-competitive-intel](https://github.com/firecrawl/skills/tree/main/skills/workflows/firecrawl-competitive-intel) - Track competitor pricing, features, and changelogs
- [firecrawl/skills](https://github.com/firecrawl/skills) - Full collection: core, workflow, and build skills for Firecrawl

<details>
<summary><strong>Skills de Microsoft</strong></summary>

133 skills especializadas para Azure SDK y Microsoft AI Foundry.
- [microsoft/cloud-solution-architect](https://github.com/microsoft/skills/tree/main/.github/skills/cloud-solution-architect) - Design well-architected Azure cloud systems
- [microsoft/copilot-sdk](https://github.com/microsoft/skills/tree/main/.github/skills/copilot-sdk) - Build applications powered by GitHub Copilot SDK
- [microsoft/azure-ai-openai-dotnet](https://github.com/microsoft/skills/tree/main/.github/plugins/azure-sdk-dotnet/skills/azure-ai-openai-dotnet) - GPT-4, embeddings, and DALL-E client for .NET
- [microsoft/azure-ai-projects-python](https://github.com/microsoft/skills/tree/main/.github/plugins/azure-sdk-python/skills/azure-ai-projects-py) - AI Foundry project client and agents for Python
- [microsoft/azure-identity-typescript](https://github.com/microsoft/skills/tree/main/.github/plugins/azure-sdk-typescript/skills/azure-identity-ts) - Microsoft Entra ID authentication for TypeScript
- [microsoft/skills](https://github.com/microsoft/skills) - Full official Microsoft agent skills collection
</details>

#### Skills de Binance
- [binance/crypto-market-rank](https://github.com/binance/binance-skills-hub/tree/main/skills/binance-web3/crypto-market-rank) - Query crypto market rankings and leaderboards
- [binance/query-token-audit](https://github.com/binance/binance-skills-hub/tree/main/skills/binance-web3/query-token-audit) - Audit token security to detect scams and honeypots
- [binance/trading-signal](https://github.com/binance/binance-skills-hub/tree/main/skills/binance-web3/trading-signal) - Monitor on-chain Smart Money buy/sell signals

---

## Skills de la Comunidad

> Para que esta lista esté siempre sincronizada con la versión en inglés, las descripciones de las skills se mantienen en inglés. Las descripciones ya traducidas se conservan.

<details>
<summary><strong>Bases de Datos Vectoriales</strong></summary>

- [qdrant/skills](https://github.com/qdrant/skills) - Agent skills for Qdrant vector search, scaling, and performance
</details>

<details>
<summary><strong>Datos y Análisis</strong></summary>

- [honeydew-ai/honeydew-ai-coding-agents-plugins](https://github.com/honeydew-ai/honeydew-ai-coding-agents-plugins) - 11 skills + MCP server for building and querying a governed semantic layer over Snowflake, Databricks, and BigQuery from coding agents (Claude Code, Codex, Cursor, Copilot CLI, Gemini CLI). Same trusted model serves BI tools and AI agents. Plugins are Apache 2.0.
- [exmergo/explore](https://github.com/exmergo/dex/tree/main/skills/explore) - Profile warehouses, verify joins, and map schemas
- [rhiever/evident-charts](https://github.com/rhiever/evident-charts/tree/main/skills/evident-charts) - Makes and critiques charts and checks the rendered image for errors
- [antvis/ava](https://github.com/antvis/AVA/tree/ai/skills/ava) - Query files and databases, reuse business definitions, and generate interactive charts
- [muend/geoai-skills](https://github.com/muend/geoai-skills) - 18 geospatial AI skills: CRS, leakage and validity checks before claims
- [bklit/bklit-ui](https://github.com/bklit/bklit-ui/tree/main/skills) - Install, theme and migrate animated React and React Native charts from the @bklit registry
- [KINGSTON-115/pid-tuning](https://github.com/KINGSTON-115/llm-pid-tuner/tree/dev/skills/pid-tuning) - Compare PID response logs and check proposed gains against step limits
- [Dsadd4/AgentFigureGallery](https://github.com/Dsadd4/AgentFigureGallery/tree/main/skills/agent-figure-gallery) - Visual taste memory, 16k+ scientific figure references, and post-render plot inspection
</details>

<details>
<summary><strong>Almacenamiento en la Nube</strong></summary>

- [backblaze-labs/claude-skill-b2-cloud-storage](https://github.com/backblaze-labs/claude-skill-b2-cloud-storage) - Manage Backblaze B2 storage: list, audit, cleanup, security, lifecycle
- [coffeefuelbump/csv-data-summarizer-claude-skill](https://github.com/coffeefuelbump/csv-data-summarizer-claude-skill) - Analyze CSV files and generate insights with visualizations
- [shepsci/kaggle-skill](https://github.com/shepsci/kaggle-skill) - Complete Kaggle integration — competition reports, dataset downloads, submissions
- [mem9-ai/drive9](https://github.com/mem9-ai/drive9/tree/main/skills/drive9) - Persistent cloud filesystem for AI agents with FUSE multi-mount, LayerFS branches, and stdio MCP
</details>

<details>
<summary><strong>Marketing</strong></summary>

- [BrianRWagner/ai-marketing-skills](https://github.com/BrianRWagner/ai-marketing-skills) - 17 marketing frameworks for outreach and audits
- [cognyai/claude-code-marketing-skills](https://github.com/cognyai/claude-code-marketing-skills) - AI marketing skills: SEO Audit, Landing Page Review, Competitor Analysis, Ad Copy Writer, Lead Qualification. 5 free skills + premium via Cogny MCP
- [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) - Universal SEO skill for website analysis
- [smixs/creative-director-skill](https://github.com/smixs/creative-director-skill) - 20+ creative methodologies (SIT, TRIZ, SCAMPER)
- [SHADOWPR0/beautiful_prose](https://github.com/SHADOWPR0/beautiful_prose) - Hard-edged writing style contract for forceful English prose
- [LeadMagic/gtm-skills](https://github.com/LeadMagic/gtm-skills) - 189+ GTM playbooks for AI agents covering marketing, sales, customer success, and revenue operations across 26 categories. Compatible with Claude Code, Codex, Cursor, GitHub Copilot, and 12+ agent platforms. [Website](https://leadmagic.io/gtm-skills)
- [Vladimir-Human/humanizer-ru](https://github.com/Vladimir-Human/humanizer-ru) - Russian AI-writing cleanup with 38 style patterns and 35 regex markers.
- [gooseworks-ai/goose-skills](https://github.com/gooseworks-ai/goose-skills) - 125 growth/GTM skills for ads, lead gen, outreach, and SEO
- [wgwtest/novel-writing](https://github.com/wgwtest/novel-writing) - Codex skill for fiction planning, drafting, and revision with viewpoint, scene-causality, dialogue, and style-preservation checks
- [chadboyda/agent-gtm-skills](https://github.com/chadboyda/agent-gtm-skills) - 18 go-to-market skills: pricing, outbound, SEO, ads, retention, and ops
- [shalintripathi/saas-marketing-agents](https://github.com/shalintripathi/saas-marketing-agents) - 19 B2B SaaS marketing skills and 97 agents, routed by one orchestrator
- [zhuyansen/backlink-guard](https://github.com/zhuyansen/backlink-guard/tree/main/skills/backlink-guard) - Vet link sources before you submit, verify listings, and audit backlinks for link spam
- [zhuyansen/new-term-radar](https://github.com/zhuyansen/new-term-radar/tree/main/skills/new-term-radar) - Find new AI model, product and repo names and size the search terms behind them
- [publora/skills](https://github.com/publora/skills) - 9 skills to schedule and publish posts on 10 social networks via Publora MCP
- [evergreentree97/k-humanizer](https://github.com/evergreentree97/K-Humanizer/tree/main/skills/k-humanizer) - Translate English into natural Korean for Korean customers; keeps prices, dates and policies exact
- [coupler-io/skills](https://github.com/coupler-io/skills) - 108 analytics skills for marketing, PPC, SEO, sales, finance and ecommerce on live data
- [adkit/ads-skills](https://github.com/adkit/ads-skills) - Create, edit and report on campaigns on 8 ad platforms through the AdKit MCP, saved as drafts
- [backtrue/thinkwithblack-skill](https://github.com/backtrue/thinkwithblack-skill) - 365 bilingual marketing skills for ads, pricing, contribution margin, and repeat purchases.
- [Affitor/affiliate-skills](https://github.com/Affitor/affiliate-skills) - 52 affiliate marketing skills: program research, content, landing pages, and tracking
- [akii-technologies-ltd/schema-markup](https://github.com/akii-technologies-ltd/akii-seo-ai-search-optimizer/tree/main/skills/schema-markup) - Audits structured data and recommends Schema.org markup.
- [email-marketing-skills-hub/ecommerce-email-marketing-specialist](https://github.com/email-marketing-skills-hub/email-marketing-skills/tree/main/skills/ecommerce-email-marketing-specialist) - Plan permission-based ecommerce email campaigns, signup forms, segments, and automations
- [akseolabs-seo/seo-coach](https://github.com/akseolabs-seo/seo-coach) - Beginner SEO coaching on your own site, one verified step at a time
- [ParthJadhav/app-store-screenshots](https://github.com/ParthJadhav/app-store-screenshots/tree/main/skills/app-store-screenshots) - Create a local editor for localized App Store and Google Play screenshots
- [ParthJadhav/ios-marketing-capture](https://github.com/ParthJadhav/ios-marketing-capture) - Automate SwiftUI screenshot capture across languages and devices in the iOS Simulator
- [nospicyplease/amazon-ppc-advanced-skills](https://github.com/nospicyplease/amazon-ppc-advanced-skills) - Amazon Ads PPC skills: diagnose drops, find growth, plan search-term harvesting
- [hyperfx-ai/marketing-skills](https://github.com/hyperfx-ai/marketing-skills) - Create, launch and optimize ads across 10+ ad platforms with AI agents via MCP, CLI and API
</details>

<details>
<summary><strong>Carrera Profesional</strong></summary>

- [vaibhavarora14/job-application-agent](https://github.com/vaibhavarora14/job-application-agent) - Privacy-first skill to discover, qualify, complete, and track your own job applications
- [socai-io/jev-social](https://github.com/socai-io/jev-social/tree/main/skills/jev-social) - Research social platforms through typed Jev actions in local Chrome
- [xianyu110/ecommerce-image-skills](https://github.com/xianyu110/ecommerce-image-skills) - 12 skills for ecommerce product images (Amazon main image, A+, banners)
- [xianyu110/ecommerce-video-skills](https://github.com/xianyu110/ecommerce-video-skills) - 12 skills for ecommerce short videos with local ffmpeg rendering
- [career-ops-hq/career-ops](https://github.com/career-ops-hq/career-ops) - Open-source AI job search agent: scores each job against your CV; you press Submit
- [evergreentree97/k-humanizer-resume](https://github.com/evergreentree97/K-Humanizer/tree/main/skills/k-humanizer-resume) - Edit Korean resumes and job applications without adding claims beyond the supplied evidence
</details>

<details>
<summary><strong>Productividad y Colaboración</strong></summary>

- [PSPDFKit-labs/nutrient-agent-skill](https://github.com/PSPDFKit-labs/nutrient-agent-skill) - Document processing: convert, OCR, and redact PII
- [RoundTable02/tutor-skills](https://github.com/RoundTable02/tutor-skills) - Transform docs or codebases into interactive StudyVaults
- [hanfang/claude-memory-skill](https://github.com/hanfang/claude-memory-skill) - Hierarchical memory system with filesystem persistence
- [salespeak-ai/buyer-eval-skill](https://github.com/salespeak-ai/buyer-eval-skill) - B2B vendor evaluation skill: 7-dimension scoring with evidence-tracked scorecards for procurement and build-vs-buy decisions
- [wrsmith108/linear-claude-skill](https://github.com/wrsmith108/linear-claude-skill) - Manage Linear issues, projects, and teams
- [Orkas-AI/video-router](https://github.com/Orkas-AI/Orkas-VideoStudio/tree/main/packages/skills/video-router) - Route video requests through deterministic agent production stages
- [anzy-renlab-ai/pronounce-word](https://github.com/anzy-renlab-ai/pronounce/tree/main/skills/pronounce-word) - Play sourced developer-jargon pronunciations with local TTS, IPA, and contested alternatives
- [chubbyguan/chubbyskills](https://github.com/chubbyguan/chubbyskills) - 14 skills for ingesting Chinese content (Douyin, Bilibili, Xiaohongshu, WeChat, X/Twitter, podcasts) into a personal knowledge base — auto image/video routing, subtitle-first transcription, RSS/YouTube subscription scheduling, and a knowledge-base MCP server
- [KKKKhazix/aihot](https://github.com/KKKKhazix/khazix-skills/tree/main/aihot) - Query Chinese AI news, current topics, and daily briefs from AIHOT through anonymous read-only requests; retain dates and original-source links. [Service terms](https://aihot.news/terms) apply separately from the MIT-licensed skill.
- [Digidai/product-manager-skills](https://github.com/Digidai/product-manager-skills) - PM operator skill across 12 domains: discovery, PRDs, SaaS metrics, pricing, launch, and stakeholder comms
- [makenotion/skills](https://github.com/makenotion/skills) - Notion API integration, database operations, and content management
- [smerchek/claude-epub-skill](https://github.com/smerchek/claude-epub-skill) - Converts markdown documents into professional EPUB ebook files
- [talkstream/ru-text](https://github.com/talkstream/ru-text) - Russian text quality: ~1,040 rules for typography, info-style, editorial, UX writing, business correspondence
- [kklimuk/docx-cli](https://github.com/kklimuk/docx-cli/tree/main/skills/docx-cli) - Work on Word .docx files in place: tracked changes, comments, forms, tables, styles.
- [stevyhacker/lokalbot-cli](https://github.com/stevyhacker/lokalbot/tree/master/.agents/skills/lokalbot-cli) - Retrieve recorded meetings and separately authorized screen memory on macOS
- [arifszn/slide-wright](https://github.com/arifszn/slide-wright) - Turns a topic into a themed HTML slide deck; exports to PowerPoint and PDF
- [luchasarie/bro-skill](https://github.com/luchasarie/bro-skill) - Re-explains the assistant's last reply or pasted text in plain language
- [Drix10/ai-news](https://github.com/Drix10/ai-resources/tree/main/skills/ai-news) - Answer "what's new in AI" questions from dated AI news briefings, citing the source posts
- [MetcalfSolutions/Satori](https://github.com/MetcalfSolutions/Satori) - Wisdom companion skill with SQLite memory vault that stays silent during pure coding work
- [kochetkov-ma/brewpage-publish](https://github.com/kochetkov-ma/claude-brewcode/tree/main/skills/brewpage-publish) - Publish text, files or folder sites to brewpage.app and return a shareable link
- [QingYunA/answer-me-with-html](https://github.com/QingYunA/answer-me-with-html/tree/main/skills/answer-me-with-html) - Answers hard questions as one readable, offline HTML page
- [tt-a1i/archify](https://github.com/tt-a1i/archify/tree/main/archify) - Turn ideas, plans, workflows, or code into interactive HTML diagrams (10 types) and explainers
- [Koloyaaa/foreign-academic-translator](https://github.com/Koloyaaa/academic-translation-toolkit) - Translate foreign academic handouts into Chinese with subject glossaries and multi-format export
- [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) - Research any topic across Reddit, X, YouTube, HN, Polymarket, and the web from the last 30 days
- [molang163/chinese-natural-reply](https://github.com/molang163/chinese-natural-reply) - Natural Chinese replies for Codex without defensive hedging
- [evergreen-it-dev/folio-wiki](https://github.com/evergreen-it-dev/folio/tree/main/skills/folio-wiki) - Read, edit and link pages of a self-hosted Folio workspace (Markdown in Git) over MCP
- [helloo1568/slidemuse](https://github.com/helloo1568/slidemuse) - Turn PDFs into styled slides and restore them as editable PPTX
- [educlopez/codevator](https://github.com/educlopez/codevator) - Plays ambient sound while Claude Code works and goes quiet when it needs your input
- [huytieu/COG-second-brain](https://github.com/huytieu/COG-second-brain) - Self-evolving Obsidian second brain: 49 skills, 10 agents, people CRM, verification loop
- [atukunare/Ywiky](https://github.com/atukunare/Ywiky) - Turn chat-pasted text and links into a verified, translated, searchable wiki knowledge base
- [nishkarsh-shah/prompt-master](https://github.com/nishkarsh-shah/prompt-master) - Prompt improver for Claude and ChatGPT that suggests a model and effort level
- [arpitpatel25/read-documents](https://github.com/arpitpatel25/ReadAnyDoc/tree/main/plugins/readanydoc-skills/skills/read-documents) - Read PDFs, scans and Office files into Markdown or cited JSON, using your own model key
- [likamrat/html-slides-editorial](https://github.com/likamrat/skills/tree/main/skills/presentations/html-slides-editorial) - Turn notes into offline HTML slides with charts, architecture diagrams and a phone reading view
</details>

<details>
<summary><strong>Desarrollo y Pruebas</strong></summary>

- [vostride/agent-qa](https://github.com/vostride/agent-qa) - Three skills for authoring natural-language web and mobile tests, triaging failures, and debugging fixes with MCP evidence
- [kranz-org/kranz-services](https://github.com/kranz-org/kranz/tree/main/skills/kranz-services) - Inspect and control live development services through Kranz MCP
- [muthuishere/hand-drawn-diagrams](https://github.com/muthuishere/hand-drawn-diagrams) - Generate hand-drawn Excalidraw diagrams from prompt
- [coderabbitai/skills](https://github.com/coderabbitai/skills) - Code review and PR autofix workflows
- [lmammino/c4-codebase-architecture](https://github.com/lmammino/c4-codebase-architecture-skill/tree/main/skills/c4-codebase-architecture) - Generate evidence-based C4 architecture docs from codebases
- [luoyuctl/agenttrace](https://github.com/luoyuctl/agenttrace/tree/master/skills/agenttrace-session-audit) - Audit AI coding-agent session health and cost
- [massimodeluisa/recursive-decomposition-skill](https://github.com/massimodeluisa/recursive-decomposition-skill) - Handle long-context tasks (100+ files) via decomposition
- [mcollina/skills](https://github.com/mcollina/skills/tree/main/skills) - Node.js core, Fastify, and TypeScript skills by Matteo Collina
- [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) - High-agency frontend skill to eliminate generic UI slop
- [Evol-ai/SkillCompass](https://github.com/Evol-ai/SkillCompass) - Local-first skill quality evaluator scoring 6 dimensions with fix suggestions and version tracking
- [smorky850612/AuraKit](https://github.com/smorky850612/Aurakit) - Full dev lifecycle skill for Claude Code: 46 modes (BUILD/FIX/DEPLOY/REVIEW/TDD/QA/DEBUG), 23 sub-agents, 6-layer OWASP+ security, ~55% token savings via Tiered Model routing
- [MohamedAbdallah-14/unslop](https://github.com/MohamedAbdallah-14/unslop) - MCP server and CLI skill that removes named AI writing patterns: tricolons, em-dash overuse, hedging stacks, sycophancy openers, and overused vocab. Lint-only audit mode, five intensity levels.
- [kubestellar/console](https://github.com/kubestellar/console) - Multi-cluster Kubernetes dashboard with 10+ built-in agent skills for performance testing, cache compliance, CI debugging, and K8s troubleshooting. MCP server bridges agents to kubeconfig and Kubernetes APIs
- [swarmclawai/swarmclaw](https://github.com/swarmclawai/swarmclaw/tree/main/skills/swarmclaw) - Operate self-hosted multi-agent runtime workflows
- [swarmclawai/karpathy-guidelines](https://github.com/swarmclawai/andrej-karpathy-skills/tree/main/skills/karpathy-guidelines) - Coding-agent guardrails for clarity, minimal diffs, and verification
- [ZeroPointRepo/youtube-skills](https://github.com/ZeroPointRepo/youtube-skills) - YouTube transcripts, search, channel data, and playlists via TranscriptAPI. Works anywhere.
- [0xheycat/isometric-game-skills](https://github.com/0xheycat/isometric-game-skills) - 20 agent-ready skills for isometric game dev: ComfyUI art pipeline, terrain, sprites, renderer, pathfinding, and more
- [sametcelikbicak/coverage-guard](https://github.com/sametcelikbicak/coverage-guard) - Enforces 100% test coverage for any JavaScript/TypeScript project. Works with Vitest, Jest, react-scripts, and more
- [sametcelikbicak/flaky-test-detector](https://github.com/sametcelikbicak/flaky-test-detector) - Detects, analyzes, and eliminates flaky tests across any test runner
- [sametcelikbicak/rolecraft](https://github.com/rolecraft-sh/rolecraft) - Zero-dependency CLI to install AI agent skills as roles & behaviors from any source. Works with opencode, claude-code, cursor, and all spec-compliant agents
- [sametcelikbicak/task-decomposer](https://github.com/sametcelikbicak/task-decomposer) - Decomposes complex requests into structured, AI-friendly task sequences
- [linhay/harmony-next.skills](https://github.com/linhay/harmony-next.skills/tree/master/harmony-next) - HarmonyOS NEXT workflows for AI coding agents
- [sarveshsea/audit-frontend-design](https://github.com/sarveshsea/memi/tree/main/skills/audit-frontend-design) - Audit frontend design debt before editing code
- [eduardo-sl/go-agent-skills](https://github.com/eduardo-sl/go-agent-skills) - 28 curated Go skills for code review, concurrency, testing, and architecture
- [fcavalcantirj/claude-code-eyes](https://github.com/fcavalcantirj/claude-code-eyes) - Camera vision for Claude Code — see hardware, screens and wiring to verify physical output
- [Shilo/pixellab-pip](https://github.com/Shilo/pixellab-pip) - Route PixelLab MCP/REST to generate, edit, and animate pixel art
- [aaddrick/attention-control](https://github.com/aaddrick/attention-control) - Air traffic control discipline for coding-agent output, tuned for ADHD reading
- [mdrbx/nerv-ui](https://github.com/mdrbx/nerv-ui/tree/master/skills/nerv-ui) - Typed React command-center components, live examples, and a portable Agent Skills-compatible skill
- [Tencent/aig-agent-redteam](https://github.com/Tencent/AI-Infra-Guard/tree/main/skills/aig-agent-redteam) - One-command Agent red-team security assessment
- [Continuum-AI-Corp/OrcaReplay](https://github.com/Continuum-AI-Corp/OrcaReplay/tree/main/skills/orca-replay) - Read a recorded agent run from its trace, replay it offline, or fork it onto another model
- [mblode/agent-skills](https://github.com/mblode/agent-skills) - 26 skills for UI audits, typography, docs, PR review, and releases
- [lukstei/slop-grader](https://github.com/lukstei/slop-grader) - Rule-based CLI tool evaluating custom rulesets to guide auto-fixing with an AI agent
- [fastcrw/crw](https://github.com/fastcrw/crw/tree/main/skills) - Search, scrape, crawl and extract the web with a self-hostable Rust binary and MCP server
- [unbrowse-ai/unbrowse](https://github.com/unbrowse-ai/unbrowse/tree/main/skill) - Search, call, and read websites through a hosted API or MCP
- [aaddrick/building-with-typesafe-jev](https://github.com/aaddrick/building-with-typesafe-jev) - Design TypeSafe Jev calls: typed questions, confidence routing, 150+ prior-art projects
- [umutbozdag/manage-skills](https://github.com/umutbozdag/agent-skills-manager/tree/main/skills/manage-skills) - Discover, create, edit, toggle, copy, and move agent skills across 11 tools from the terminal
- [ameyalambat128/swiftui-skills](https://github.com/ameyalambat128/swiftui-skills) - Apple-authored SwiftUI and platform guidance extracted from Xcode
- [AppDeploy-AI/skills](https://github.com/AppDeploy-AI/skills) - Deploy apps with full stack and get a live URL back
- [ChaosRealmsAI/agent-cli-spec](https://github.com/ChaosRealmsAI/agent-cli-spec) - CLI design spec — 98 rules for building agent-safe CLI tools
- [chrisvoncsefalvay/claude-d3js-skill](https://github.com/chrisvoncsefalvay/claude-d3js-skill) - D3 charts and interactive data visualizations
- [conorluddy/ios-simulator-skill](https://github.com/conorluddy/ios-simulator-skill) - Interact with iOS Simulator for testing
- [dadwadw233/claude-code-harness](https://github.com/dadwadw233/claude-code-harness) - Harness blueprint skill for request assembly, control loops, memory boundaries, permissions, and recovery
- [dadwadw233/claude-code-philosophy](https://github.com/dadwadw233/claude-code-philosophy) - Skill for reviewing and structuring agent products around harnesses, memory, permissions, recovery, and UX
- [dragon1086/claude-skills](https://github.com/dragon1086/claude-skills) - Analyzes prompts and recommends optimal tools, skills, agents, and orchestration patterns
- [frmoretto/stream-coding](https://github.com/frmoretto/stream-coding) - Stream Coding methodology
- [gapmiss/obsidian-plugin-skill](https://github.com/gapmiss/obsidian-plugin-skill) - Obsidian.md plugin development
- [glacierphonk/naming](https://github.com/glacierphonk/naming) - Metaphor-driven naming for products, SaaS, brands, and open source projects
- [knot0-com/vibe-testing](https://github.com/knot0-com/vibe-testing) - Pressure-test spec documents with LLM reasoning before writing code
- [kylehughes/the-unofficial-swift-concurrency-migration-skill](https://github.com/kylehughes/the-unofficial-swift-concurrency-migration-skill) - Swift Concurrency Migration guide
- [lackeyjb/playwright-skill](https://github.com/lackeyjb/playwright-skill) - Browser automation for testing web apps
- [rickygao/specrate](https://github.com/rickygao/specrate) - Manage specs and changes in a structured workflow
- [yshishenya/stitchflow](https://github.com/yshishenya/stitchflow) - Stitch UI generation with local HTML and screenshots
- [zxkane/aws-skills](https://github.com/zxkane/aws-skills) - AWS development with CDK best practices
- [LeulAria/Aria-Icons](https://github.com/LeulAria/Aria-Icons/tree/main/skills) - Search 1.4M open-source icons and add them to a project as source files
- [Grit-77/checking-delivery](https://github.com/Grit-77/done-is-a-claim/tree/main/skills/checking-delivery) - Check delivery at its destination and separate acknowledgements from verified consumer results.
- [cyphercodes/location-picker](https://github.com/cyphercodes/location-picker/tree/master/skills/location-picker) - Add a map field that captures one latitude/longitude to web forms and apps
- [mobbin/skills](https://github.com/mobbin/skills) - Search real app screens, flows and website sections on Mobbin to ground UI design
- [swiftlysingh/excalidraw-cli](https://github.com/swiftlysingh/excalidraw-cli/tree/main/skills/excalidraw-cli) - Turn a text DSL, JSON, or Graphviz DOT into an editable, auto-laid-out Excalidraw diagram
- [ukorvl/lightweight-charts-react-components](https://github.com/ukorvl/lightweight-charts-react-components/tree/main/skills/lightweight-charts-react-components) - React financial-chart integration recipes for coding agents
- [armanckeser/github-stars-organizer](https://github.com/armanckeser/stard/tree/main/skills/github-stars-organizer) - Search your GitHub stars before suggesting a library; sort and prune stars
- [Innei/ryugi](https://github.com/Innei/ryugi) - Agent-drawn artboards, design docs, slides and verify pages; comments go back to the agent
- [orbi-build/orbi](https://github.com/orbi-build/orbi/tree/main/integrations/claude-plugin/skills) - Draft and suggest GitHub Issues an AI agent can deliver as reviewed PRs
- [ateymoori/android-ui-check](https://github.com/ateymoori/oh-my-android/tree/main/skills/android-ui-check) - Drive and check an Android app's UI on the emulator through Oh My Android MCP tools
- [tiptreesystems/lacuna-code-to-paper](https://github.com/tiptreesystems/lacuna-research-mcp/tree/main/skills/lacuna-code-to-paper) - Trace an ML repository to its recorded research papers via Lacuna MCP
- [tiptreesystems/lacuna-prior-work](https://github.com/tiptreesystems/lacuna-research-mcp/tree/main/skills/lacuna-prior-work) - Compare a proposed ML method with prior papers and research directions via Lacuna MCP
- [onehumanbeing/handsy](https://github.com/onehumanbeing/esp32-iphone-agent/tree/main/skills/handsy) - See and operate a real iPhone through an ESP32-S3 board with the esp32agent CLI or MCP
- [cyucelen/isola](https://github.com/cyucelen/isola/tree/main/skills/isola) - Run per-worktree dev services, ports and databases with the isola CLI
- [cyucelen/isola-init](https://github.com/cyucelen/isola/tree/main/skills/isola-init) - Configure isola for a repo: services, env and per-worktree databases
- [tw93/mole](https://github.com/tw93/Mole/tree/main/skills/mole) - Drive the Mole CLI on macOS and Windows: disk usage, cleanup preview, system health
- [orwa-mahmoud/nightshift](https://github.com/orwa-mahmoud/nightshift) - Long coding-agent shifts: persistent punch list, clock-out gate, recovery and receipts
- [ScrapingBee/scrapingbee-cli](https://github.com/ScrapingBee/scrapingbee-cli) - Scrape pages, crawl sites, and get Google, Amazon and YouTube data via the ScrapingBee API
- [buddy/buddy](https://github.com/buddy/buddy-plugin/tree/main/skills/buddy) - Deploy apps to Buddy sandboxes, expose local ports and run pipelines with the bdy CLI
- [cloudishai/cloudish](https://github.com/cloudishai/skills/tree/main/skills/cloudish) - Deploy a Dockerfile or folder to a live URL, built server-side with no local Docker.
- [soba-labs/langchain-agent-skills](https://github.com/soba-labs/langchain-agent-skills) - LangChain, LangGraph, LangSmith and Deep Agents development skills
- [hyper-elements/hyper-elements](https://github.com/hyper-elements/hyper-elements/tree/main/skills/hyper-elements) - Write emails, web pages, PDFs and images as React components
- [hyper-elements/email-testing](https://github.com/hyper-elements/hyper-elements/tree/main/skills/email-testing) - Preview and check any HTML email in Outlook, Gmail, Apple Mail, Yahoo and AOL
- [felipebasurto/unslop-ui](https://github.com/felipebasurto/unslop-ui/tree/main/skills/unslop-ui) - Removes AI tells from UI copy, charts and dashboards, and reports what it cut.
- [alexgaoth/find-reverse-engineered](https://github.com/alexgaoth/awesome-reverse-engineered/tree/main/plugin/skills/find-reverse-engineered) - Find an open-source reverse-engineered tool for a closed app, API, device or file format
- [testdino-hq/playwright-skill](https://github.com/testdino-hq/playwright-skill) - Playwright testing guides for end-to-end tests, page object models, CI/CD setup, Cypress or Selenium migration, and CLI automation
- [nagisanzenin/claude-code-production-grade-plugin](https://github.com/nagisanzenin/claude-code-production-grade-plugin) - Claude Code plugin with 14 bundled skills that run a multi-agent pipeline from idea to production-ready SaaS
- [alexgreensh/eval-genius](https://github.com/alexgreensh/eval-genius) - Eval decision and gating skill: deterministic-first checks, CI gate ends PASS/FAIL/CANNOT-MEASURE
- [Phelan164/codex-howto engineering-loop](https://github.com/Phelan164/codex-howto/tree/main/skills/engineering-loop) - Evidence-first coding loop with scoped changes, testing, review, handoff, and efficiency measurement
- [santowilem/clone-ui](https://github.com/santowilem/skills/tree/main/skills/clone-ui) - Pixel-faithful UI cloning from URL, screenshot, or Figma with anti-hallucination verification
- [tungnk123/mobile-best-practices](https://github.com/tungnk123/mobile-best-practices) - Searchable database of 2,461 mobile development best practices for Android, iOS, Flutter, and React Native
- [gfargo/tui-design-skill](https://github.com/gfargo/tui-design-skill) - Design and review clean, professional terminal UIs and CLIs
- [hlibsuslov/telegram-bot-ui](https://github.com/hlibsuslov/telegram-bot-ui) - Designs Telegram bot screens, keyboards, widgets and Mini Apps against the current Bot API
- [ohad6k/prelaunch-check](https://github.com/ohad6k/VibeRaven/tree/main/plugins/viberaven-hosted/skills/prelaunch-check) - Reviews Supabase migrations for RLS and grant gaps and replays two requests on fresh PostgreSQL.
- [BingoWon/apple-dev-docs](https://github.com/BingoWon/apple-rag-mcp/tree/main/skills/apple-dev-docs) - Search Apple Developer docs and WWDC transcripts, browse SwiftUI/UIKit, fetch pages
- [DeadInternetStudios/100x-engineer-skill](https://github.com/DeadInternetStudios/100x-engineer-skill) - Engineering skill and CLI with formal property checks and second-model review.
- [awesome-aeco/awesome-aeco](https://github.com/awesome-aeco/Awesome-AECO/tree/main/skills/awesome-aeco) - Checks existing open-source AECO tools (BIM, IFC, CAD, Revit, GIS) before building a new one
- [komako-workshop/stringers](https://github.com/komako-workshop/stringers/tree/main/skills/stringers) - Mobile app toolbox: 204 iOS UI styles, paywall flows, 520K-app MCP, and App Store preflight scanner
- [SuresoftTechnologies/dvera-plugin](https://github.com/SuresoftTechnologies/dvera-plugin) - Generate and run C/C++ unit and integration tests with Suresoft CT
- [redhat-et/ripwire](https://github.com/redhat-et/ripwire/tree/main/skills) - Skills that run a ranked call-graph map, blast radius and quality-delta checks
- [sendbird/sendbird-client-plugin](https://github.com/sendbird/sendbird-client-plugin/tree/main/plugins/sendbird-client/skills) - Sendbird Chat, UIKit and Calls for iOS, Android, React and React Native apps
- [wasp-lang/wasp-agent-plugins](https://github.com/wasp-lang/wasp-agent-plugins) - Official skills for building and deploying full-stack Wasp apps
- [educlopez/ui-craft](https://github.com/educlopez/ui-craft) - Design judgment for coding agents: flags generic UI, scores each screen, iterates until it passes
- [openqodex/openqodex](https://github.com/openqodex/openqodex/tree/main/skills/openqodex) - Reviews your change with scanners and a separate reviewer before you push
- [akseolabs-seo/cinematic-ui](https://github.com/akseolabs-seo/cinematic-ui) - Plan websites like a film: director, shot list, then screen the rendered frames
- [andreabuttarelli/feega](https://github.com/andreabuttarelli/feega/tree/main/skills/feega) - Set up visual editing for a running web app and write markup Feega can edit back
- [hermes-labs-ai/lintlang](https://github.com/hermes-labs-ai/lintlang/tree/main/skills/lintlang) - Check agent instructions for ambiguous tools and missing stop conditions offline
- [alebgl77/agent-evaluation](https://github.com/alebgl77/claude-inc/tree/main/skills/agent-evaluation) - Compare paired runs with and without a skill, including negative controls and per-task regressions
- [gal064/muxflow](https://github.com/gal064/muxflow/tree/main/skills/muxflow) - Find, inspect, and resume coding-agent sessions on your Muxflow hosts.
- [flaviomartil/herdr-jev](https://github.com/flaviomartil/herdr-jev) - Multi-model triage and advisor-implementer-reviewer orchestration for coding agents
- [henriquegpb/microinteraction-polish](https://github.com/henriquegpb/microkit/tree/main/plugins/microkit/skills/microinteraction-polish) - Audit React UIs for missing interaction feedback and fix each gap with MicroKit shadcn components
- [mestrecs/parallel-worktree-pr-merge-end-to-end](https://github.com/mestrecs/skills/tree/main/skills/parallel-worktree-pr-merge-end-to-end) - Run parallel coding chats on one repo: worktree, test queue, PR, cross-model review, merge
- [mestrecs/cross-model-code-review-codex-gemini-claude](https://github.com/mestrecs/skills/tree/main/skills/cross-model-code-review-codex-gemini-claude) - Review a PR with a different model (Codex, Gemini, fresh Claude); verdict tied to one commit
- [mestrecs/codex-gemini-subagents-for-claude-code](https://github.com/mestrecs/skills/tree/main/skills/codex-gemini-subagents-for-claude-code) - Run Claude Code helper subagents on Codex or Gemini CLI per chat, enforced by a hook
- [mestrecs/claude-code-subagent-model-routing](https://github.com/mestrecs/skills/tree/main/skills/claude-code-subagent-model-routing) - Route Claude Code subagents to Haiku, Sonnet or Opus by declared job, enforced by a hook
- [mestrecs/stale-worktree-branch-pr-cleanup](https://github.com/mestrecs/skills/tree/main/skills/stale-worktree-branch-pr-cleanup) - Dry-run-first sweep of merged, idle worktrees, branches and stale PRs left by AI chats
- [TencentEdgeOne/edgeone-makers-tools](https://github.com/TencentEdgeOne/edgeone-makers-tools) - Build and deploy on EdgeOne Makers
- [suzhe-ai/suzhe-ui](https://github.com/suzhe-ai/suzhe-ui/tree/main/skills/suzhe-ui) - Minimalist web UI design skill with two layout registers and device-tier performance rules
- [Cap-go/capgo-skills](https://github.com/Cap-go/capgo-skills) - Capacitor skills: live updates, native builds, plugins, upgrades and mobile best practices
- [disciplined-vibe-coding](https://github.com/bmtrnavsky/disciplined-vibe-coding) - Coding-agent skill pack for non-engineers: a Define/Plan/Build/Verify loop, stakes tiers, and behavioural tests that refuse to ship past a failed check.
- [thegruber/linkpeek](https://github.com/thegruber/linkpeek/tree/main/skills/linkpeek) - Link previews and LLM link checks with SSRF-safe fetching for TypeScript
- [LumioGames/LGUI](https://github.com/LumioGames/LGUI) - Engine-independent game UI framework and agent skills with browser preview and Unity export.
- [khasky/awesome-agent-skills](https://github.com/khasky/awesome-agent-skills) - 50 skills: code review, security and performance audits, test writing, debugging, git history
- [yushui2022/moltskin-browser](https://github.com/yushui2022/Moltskin-Browser/tree/main/skills/moltskin-browser) - Test web flows across separate signed-in Chromium profiles with the local Moltskin CLI
- [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance) - Skills for modern web best practices (HTML, CSS, JS) and Manifest V3 Chrome Extensions
- [ivan-magda/mobile-design-skills](https://github.com/ivan-magda/mobile-design-skills) - Design skills for iOS Liquid Glass and Android Material 3 Expressive UIs
- [EschatiaLabs/reevesagents](https://github.com/EschatiaLabs/reevesagents/tree/master/skills/reevesagents) - Drive Claude Code, Codex, Kimi and other coding CLIs in tmux from your session over MCP
- [holakirr/snow-ui](https://github.com/holakirr/snow-ui/tree/main/skills/snow-ui) - Add Snow UI components to React 19 projects and test dashboard filters and keyboard focus
- [pnetcloud/plex](https://github.com/pnetcloud/plex-ai/tree/portable/skills/plex) - Coordinates specialist coding agents with per-role model profiles.
- [staystrongluo-eng/lceda-layout-skill](https://github.com/staystrongluo-eng/lceda-layout-skill) - Rule-driven EasyEDA Pro PCB layout, auditing and DRC verification.
- [bunind/gtc-tokens](https://github.com/bunind/gtc-tokens/tree/main/skill) - Audit, create, sync and import Global/Theme/Component design tokens
- [vishalhabib99/mcp-doctor](https://github.com/vishalhabib99/mcp-doctor/tree/main/plugin/skills/mcp-doctor) - Lint and fix MCP server source: tool descriptions, parameters, errors, security
- [kodaforge/fable5-mode](https://github.com/kodaforge/fable5-mode) - Claude Code skill and guard hooks for plan gates, self-verification, and sub-agent routing
- [YuqingNicole/variant-design-skill](https://github.com/YuqingNicole/variant-design-skill) - Turns one brief into three comparable UI directions (A/B/C), with snapshot undo and UX review
- [ops0-ai/oxid](https://github.com/ops0-ai/oxid/tree/main/integrations/claude-code/oxid) - Run Terraform and OpenTofu with per-resource locks, stale-plan checks and run history
</details>

<details>
<summary><strong>Ingeniería de Contexto</strong></summary>

- [DrDroidLab/setup-open-index](https://github.com/DrDroidLab/open-index/blob/main/skills/setup-open-index/SKILL.md) - Set up structured context graphs with hybrid search and read/write MCP access
- [muratcankoylan/context-compression](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/tree/main/skills/context-compression) - Compression strategies for long-running sessions
- [muratcankoylan/memory-systems](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/tree/main/skills/memory-systems) - Design short-term and graph-based memory architectures
- [TerminallyLazy/tree-ring-memory](https://github.com/TerminallyLazy/Tree-Ring-Memory/tree/main/skills/tree-ring-memory) - Lifecycle-aware local memory with recall, evidence, audit, and forgetting
- [ohad6k/ditto](https://github.com/ohad6k/ditto) - Mine Claude Code and Codex session logs into local, evidence-backed agent profiles
- [k-kolomeitsev/data-structure-protocol](https://github.com/k-kolomeitsev/data-structure-protocol) - Graph-based memory for faster context and safer refactors
- [fockus/skill-memory-bank](https://github.com/fockus/skill-memory-bank) - Cross-agent long-term project memory via `.memory-bank/` for Claude Code, Cursor, Windsurf, Cline, Kilo, OpenCode, Pi Code, Codex — bundles TDD / SOLID / Clean Architecture / FSD rules and 18 dev-toolkit commands
- [swarmclawai/swarmvault](https://github.com/swarmclawai/swarmvault/tree/main/skills/swarmvault) - Build local knowledge vaults and context packs
- [Necmttn/ax-extract-workflow](https://github.com/Necmttn/ax/tree/main/skills/ax-extract-workflow) - Reconstruct shipped workflows from local ax sessions, commits, skills, and subagent traces
- [qualixar/superlocalmemory](https://github.com/qualixar/superlocalmemory) - Local-first persistent memory for coding agents via MCP, with governed recall
- [jakedahn/pomodoro](https://github.com/jakedahn/pomodoro) - System Skill Pattern — skills that remember and improve
- [yzfly/Mind-Cloning-Engineering](https://github.com/yzfly/Mind-Cloning-Engineering) - Mind cloning with LLM skills
- [JayPokale/Chisle](https://github.com/JayPokale/Chisle/tree/main/skills/chisle) - Cuts agent tokens: terse answers, lean code, trimmed tool output; benchmarked
- [vshulcz/deja-vu](https://github.com/vshulcz/deja-vu) - Cross-agent memory skills (deja-history, deja-search, deja-reflect) across 43 coding agents
- [Qiuner/birdview](https://github.com/Qiuner/birdview) - Map architecture and constraints to source evidence, review planned changes, and record checks.
- [cocoindex-io/ccc](https://github.com/cocoindex-io/cocoindex-code/tree/main/skills/ccc) - AST-based semantic code search over a local repo for coding agents: CLI, skill and MCP server
- [shifulegend/claude-ready](https://github.com/shifulegend/claude-ready) - Audit a repo and scaffold lean CLAUDE.md, scoped rules, and Claude Code settings
- [writeitai/remember](https://github.com/writeitai/remember-stack/tree/main/skills/remember) - RememberStack is Apache-2.0 open-source memory infrastructure for AI agents.
</details>

<details>
<summary><strong>Cripto y Datos de Mercado</strong></summary>

- [coinpaprika/coinpaprika-api](https://github.com/coinpaprika/skills/tree/main/coinpaprika-api) - Crypto market data for 12,000+ coins and 350+ exchanges
- [coinpaprika/dexpaprika-api](https://github.com/coinpaprika/skills/tree/main/dexpaprika-api) - DEX pools, tokens, and OHLCV across 36 chains
- [HeyVincent-ai/agent-skills](https://github.com/HeyVincent-ai/agent-skills) - Polymarket prediction market trading for agents
- [kukapay/crypto-skills](https://github.com/kukapay/crypto-skills) - Cryptocurrency, web3 and blockchain skills
- [RioTheGreat-ai/agentfund-skill](https://github.com/RioTheGreat-ai/agentfund-skill) - Crowdfunding for AI agents on Base chain - milestone escrow
- [kybernetwork/kyberswap-skills](https://github.com/kybernetwork/kyberswap-skills) - Token swap quotes and transactions across 18 EVM chains
- [zhuyansen/daily-alpha-scanner](https://github.com/zhuyansen/daily-alpha-scanner) - Daily on-chain research with OKX OnchainOS: hot tokens, smart money, meme launches, token risk
- [0xArchiveIO/backtest](https://github.com/0xArchiveIO/0xarchive-quant/tree/main/skills/backtest) - Test Hyperliquid trading strategies with backtests and out-of-sample checks
- [komako-workshop/digital-oracle](https://github.com/komako-workshop/digital-oracle) - Compare Polymarket and Kalshi odds with credit spreads and interest rates
</details>

<details>
<summary><strong>Educación y Enseñanza</strong></summary>

- [YujxZJCN/teaching-skills](https://github.com/YujxZJCN/teaching-skills) - University teaching lifecycle for professors: course design, lessons, exams, grading (Codex: YujxZJCN/teaching-skills-codex)
- [DeanChensj/jiangshan-atlas](https://github.com/DeanChensj/jiangshan-map/tree/main/skills/jiangshan-atlas) - Locate Chinese historical events, classical poems, ancient places, and figure trajectories
- [lynote-ai/ai-tutor](https://github.com/lynote-ai/ai-study-agent/tree/main/skills/ai-tutor) - Plan source-grounded study sessions with table-driven action permissions
</details>

<details>
<summary><strong>Creatividad y Medios</strong></summary>

- [Alisa0808/vibe-creating-skill](https://github.com/Alisa0808/vibe-creating-skill) - Rewrite rough ideas into model-ready text-to-video prompts (Seedance, Sora, Kling, Veo); bilingual EN/中文
- [NoizAI/skills](https://github.com/NoizAI/skills) - Human-like TTS skills with tested speaking styles, emotional tone, and local or cloud voice backends
- [jangtrinh/design-os](https://github.com/jangtrinh/design-os) - Free design skills and verification gates for Claude Code, Codex, Gemini CLI and Antigravity
- [vargHQ/how-to-make-ai-video](https://github.com/vargHQ/skills/tree/main/how-to-make-ai-video) - How to make any AI video: find the skill, the options to show and the steps. No key needed.
- [liyupi/memecub](https://github.com/liyupi/memecub) - Search memes, GIFs and Chinese 表情包 by feeling, and place them into articles
- [krisyangdev/motionboard](https://github.com/krisyangdev/motionboard) - Make launch films from 38 Apple and Linear shot recipes, rebuilt in HyperFrames (HTML + GSAP).
- [0xS4N4TG/kinetograph](https://github.com/0xS4N4TG/kinetograph/tree/main/packages/cli/skills/kinetograph) - Write, check and render Remotion-style TypeScript videos without a browser
- [skulitom/pixelbolt-pixel-art](https://github.com/skulitom/Pixelbolt/tree/main/skills/pixel-art) - Make, fix and export pixel art sprites, tiles, effects and short animations from JSON recipes
- [qrdxinc/generate-qr](https://github.com/qrdxinc/qrdx/tree/main/skills/generate-qr) - Generate styled QR codes as SVG, PNG, WebP or EPS with colors, frames and logos
- [iart-ai/motion-design-skills](https://github.com/iart-ai/motion-design-skills) - Nine motion design skills: After Effects, logo animation, Remotion, beat-sync editing and more
- [jangtrinh/design-os-figma-plugin](https://github.com/jangtrinh/design-os-figma-plugin) - Free CLI bridge letting Claude Code or Codex read and edit the file open in Figma Desktop
- [jangtrinh/design-os-3d-blender](https://github.com/jangtrinh/design-os-3d-blender) - Free skills and MCP server for modelling, verifying and rendering 3D in headless Blender
- [jangtrinh/design-os-studio](https://github.com/jangtrinh/design-os-studio) - Free design skills for DESIGN:OS Studio, a GPU interface design tool with code output
- [marvtub/takes-video-edit](https://github.com/marvtub/takes-public/tree/main/skills/takes-video-edit) - Cut, caption and reframe talking-head takes in the Takes Mac app, from your agent
- [AtlasCloudAI/atlas-cloud-skills](https://github.com/AtlasCloudAI/atlas-cloud-skills) - Generate images and videos and call 300+ AI models from your coding agent via Atlas Cloud
- [fendouai/viralforge](https://github.com/fendouai/ViralForge/tree/main/skills/viralforge) - Analyze video structure and export editable projects via CLI and MCP
- [Azhi-ss/academic-figure-skills](https://github.com/Azhi-ss/academic-figure-skills) - 3-skill pack for publication-ready academic figures and architecture diagrams: grounds structure in repos/papers (`fig-analyze`), renders and visually audits with 3+1 style profiles (`fig-draw`), and exports editable PowerPoint with native text boxes (`fig-pptx`)
- [mintdotgg/mint-threejs-skills](https://github.com/mintdotgg/mint-threejs-skills) - Build, debug and verify Three.js apps and games, using Mint MCP for 3D assets
- [educlopez/diorama](https://github.com/educlopez/diorama) - Builds animated isometric illustrations in one HTML file: SVG figures, 3D worlds, pixel art
- [riffkit/riffsheet](https://github.com/riffkit/riffsheet) - Break down a short video shot by shot on your own machine, with measured cuts and captions
- [Melvynx/video-agent-skills](https://github.com/Melvynx/video-agent-skills) - Script, edit and publish Shorts, Reels and YouTube videos with a local render engine
- [AThevon/genjutsu](https://github.com/AThevon/genjutsu) - Motion, design systems and whole websites for Web, Jetpack Compose and SwiftUI
- [kaomei/stickman-video-director](https://github.com/kaomei/stickman-video-director) - Turn scripts or topics into voiced, captioned 2D stickman videos across 18 visual styles locally.
- [pihu26112005/ghibli-stickman-story](https://github.com/pihu26112005/claude-editing-skills/tree/main/skills/168-ai-ghibli-stickman-story) - Turn one story idea into a painted stick-figure reel: AI video prompts per shot, then assembly
- [pihu26112005/one-take-ink-story](https://github.com/pihu26112005/claude-editing-skills/tree/main/skills/169-ai-one-take-ink-story) - Plan an ink-wash story reel filmed as one continuous camera move, with AI video prompts
- [yuzhang-zhong/roblox-style-video](https://github.com/yuzhang-zhong/roblox-style-video/tree/main/skills/roblox-style-video) - Storyboard vertical Roblox shorts and preview R6 and R15 avatar proportions locally
- [magichourhq/skills](https://github.com/magichourhq/skills) - MIT-licensed AI video, image, lip sync and audio generation skills for coding agents (API key)
- [flatlogic/cadground](https://github.com/flatlogic/cadground/tree/master/.agents/skills/cadground) - Inspect and measure real-world 3D scans and reconstruct editable CAD with a virtual drone.
- [37degree-studio/linejig](https://github.com/37degree-studio/linejig) - Draws interactive 3D line illustrations in three.js: one object, one part that answers the pointer
- [kiselas/every-frame-is-code](https://github.com/kiselas/every-frame-is-code) - Films, explainers and vertical shorts drawn in code and rendered to MP4
- [Viprasol-Tech/claude-video-editing-skills](https://github.com/Viprasol-Tech/claude-video-editing-skills) - Cut, caption, grade and deliver reels, vlogs and podcasts locally with FFmpeg and Whisper
- [Will-hxw/drawio-diagram-builder](https://github.com/Will-hxw/drawio-diagram-builder/tree/main/skills/drawio-diagram-builder) - Author editable draw.io scientific figures with offline 3x PNG, LaTeX PDF, and SVG export
</details>

<details>
<summary><strong>Escritura y Narrativa</strong></summary>

- [danjdewhurst/story-skills](https://github.com/danjdewhurst/story-skills) - 16 skills for planning, tracking, and drafting fiction in markdown (worldbuilding, characters, plot, scenes, chapters, revision, continuity), plus a CLI that checks continuity
- [manavmishra/ZeroSlop](https://github.com/manavmishra/ZeroSlop) - Flags stock AI phrasing, guides the edit, checks names, numbers, quotes and links
- [federicodeponte/autonomous-research](https://github.com/federicodeponte/opendraft/tree/master/skills/autonomous-research) - Drafts research papers and literature reviews from one topic, with checked DOIs
- [duyunzhoudyz/gongwen](https://github.com/duyunzhoudyz/dyz-gongwen-skills/tree/main/skills/gongwen) - Chinese official document writing: drafting, review, GB/T 9704 formatting; no fabrication
- [foreverse-app/character-card-skills](https://github.com/foreverse-app/character-card-skills) - Roleplay character card authoring skills (EN/ZH), style-anchor fusion, and AI-flavor detectors
- [ilyautov/humanizer-ru](https://github.com/ilyautov/humanizer-ru/tree/main/skills/humanizer-ru) - Edit Russian drafts and flag changes to dates, numbers and names between revisions
- [Aboudjem/humanizer-skill](https://github.com/Aboudjem/humanizer-skill) - Finds 55 AI-sounding writing habits, rewrites in one of five voices, optional 0-100 score
</details>

<details>
<summary><strong>Medios y Contenido</strong></summary>

- [tubeagentkit/youtube-transcript-skills](https://github.com/tubeagentkit/youtube-transcript-skills) - Fetch YouTube transcripts, search videos/channels, browse channels, and extract playlists via getyoutubetranscript.com's free-tier API
- [video-db/skills](https://github.com/video-db/skills) - VideoDB lets an AI agent watch, search and clip video. Works in Claude, ChatGPT, Claude Code, Cursor and any MCP client.
- [obendidi/trackflow](https://github.com/obendidi/trackflow/tree/main/skills/trackflow) - Local Apache-2.0 ONNX people/object tracking, track search, line counting, and Parquet export
- [tasteray/skills](https://github.com/tasteray/skills) - Uncover user taste through conversation and explain culture picks across movies, books, and games
</details>

<details>
<summary><strong>Seguridad</strong></summary>

- [mhattingpete/claude-skills-marketplace](https://github.com/mhattingpete/claude-skills-marketplace) - Digital forensics analysis and investigation
- [grittygrease/safe-encryption-skill](https://github.com/grittygrease/safe-encryption-skill) - Modern encryption alternative to GPG/PGP with post-quantum support
- [jthack/threat-hunting-with-sigma-rules-skill](https://github.com/jthack/threat-hunting-with-sigma-rules-skill) - Hunt for threats using Sigma detection rules
- [Reware-Labs/securitycards](https://github.com/Reware-Labs/securitycards) - Fetch version-pinned secure-coding rules for the libraries a project uses
- [Echolonius/safe-agent-commerce](https://github.com/Echolonius/the-penniless-agent/tree/main/skills/safe-agent-commerce) - Safety rules for agents that earn or spend money: check payment proof before doing any work
- [goul4rt/lgpd-skills](https://github.com/goul4rt/lgpd-skills) - Audit and implement LGPD (Brazil data protection) and ECA Digital compliance in code
- [sandhiveio/How-Could-I-Be-Hacked](https://github.com/sandhiveio/How-Could-I-Be-Hacked) - Local PR security checks adapted from real open-source reviews
- [ParetoSecurity/passlet](https://github.com/ParetoSecurity/passlet/tree/main/plugins/passlet-dev/skills/passlet) - Runs git and gh with short-lived GitHub tokens for approved repos, each grant approved by Touch ID
- [modulate-ai/velma-skills](https://github.com/modulate-ai/velma-skills) - Agent skills for Velma voice AI: deepfake and AI music detection, PII redaction and transcription
- [ivan-magda/swift-security-skill](https://github.com/ivan-magda/swift-security-skill) - Keychain, biometric auth, CryptoKit and Secure Enclave guidance for Apple platform code
- [mountain-beaver/vps-forge](https://github.com/mountain-beaver/vps-forge/tree/main/skills/vps-forge) - Set up, harden and audit Debian/Ubuntu servers, with timed rollback of SSH changes
- [hermes-labs-ai/little-canary](https://github.com/hermes-labs-ai/little-canary/tree/main/skills/little-canary) - Replay recorded model responses offline to check prompt injection screening decisions
</details>

<details>
<summary><strong>Integración y Automatización</strong></summary>

- [c5huracan/meyhem](https://github.com/c5huracan/meyhem) - Agent-native web search with feedback-driven ranking via REST API and MCP server
- [caopulan/Notification-Skill](https://github.com/caopulan/Notification-Skill) - Send message notifications for agent workflows
- [commune-dev/commune-skill](https://github.com/commune-dev/commune-skill) - Agent-native email inbox — permanent @commune.ai address with full send/receive, semantic search, triage, and webhooks
- [ComposioHQ/composio](https://github.com/ComposioHQ/composio) - Connect AI agents to 1000+ external apps with managed authentication
- [fabioc-aloha/spotify-skill](https://github.com/fabioc-aloha/spotify-skill) - Spotify API integration
- [gmickel/sheets-cli](https://github.com/gmickel/sheets-cli) - Google Sheets CLI automation
- [Ivlad003/plugins](https://github.com/Ivlad003/plugins) - Query and analyze Datadog logs, metrics, monitors, and traces directly from Claude Code via REST API
- [SawyerHood/dev-browser](https://github.com/SawyerHood/dev-browser) - Web browser capability for agents
- [techgangboss/agentstore](https://github.com/techgangboss/agentstore) - Open-source plugin marketplace with CLI install
- [transloadit/skills](https://github.com/transloadit/skills) - Media processing: video encoding, image manipulation, OCR
- [voygr-tech/placecall](https://github.com/voygr-tech/placecall/tree/main/skills/placecall) - Places real phone calls to US businesses and returns the outcome and transcript
- [MSG91/m91-skill](https://github.com/MSG91/m91-skill) - Ask a human for approval on their phone before risky agent actions
- [ajnart/self-host](https://github.com/ajnart/self-host) - Agent installs self-hosted apps and sets up admin accounts, API keys and app links
- [777genius/agent-notifications](https://github.com/777genius/agent-notifications/tree/main/skills/agent-notifications) - Send desktop attention and progress alerts through an installed notification plugin
- [radres/call-me](https://github.com/radres/call-me/tree/main/skill) - Calls or texts your phone and returns your spoken answer as text; needs the paid /call-me app
- [LazyAGI/workflow-agent-kit](https://github.com/LazyAGI/LazyMind/tree/main/skills/workflow-agent-kit) - Inspect durable LazyMind workflow tasks and review their output artifacts through MCP
- [Vladimir-Human/ru-marketplace-mcp](https://github.com/Vladimir-Human/ru-marketplace-mcp) - Search, product cards, reviews and price comparison across 12 Russian and Chinese marketplaces
- [deapi-ai/claude-code-skills](https://github.com/deapi-ai/claude-code-skills) - AI media generation: images, video, speech, music, transcription and OCR via the deAPI.ai API
- [taxueseek/argo](https://github.com/taxueseek/argo) - Multi-engine search, web/PDF fetch, and evidence verification across 300+ sources (MCP/CLI)
- [mvanhorn/cli-printing-press](https://github.com/mvanhorn/cli-printing-press) - Generates agent-first Go CLIs, Claude Code skills and MCP servers for any API or website
- [Nimbleway/web-router](https://github.com/Nimbleway/webrouter/tree/main/skills/web-router) - Search for web sources and verify claims against the original pages using WebRouter MCP tools
- [dcc-mcp-core](https://github.com/dcc-mcp/dcc-mcp-core/tree/main/.agents/skills/dcc-mcp-core) - Rust/Python foundation for MCP control of Maya, Blender, Houdini and other DCC hosts
- [hookdeck/webhook-skills](https://github.com/hookdeck/webhook-skills) - Webhook integration skills for Stripe, Shopify, GitHub, and more with signature verification
- [mnfst/free-llm-apis](https://github.com/mnfst/awesome-free-llm-apis/tree/main/free-llm-apis) - Pick a free LLM provider with a permanent free tier and configure the API key
- [tinyfish-io/tinyfish-websearch](https://github.com/tinyfish-io/tinyfish-web-agent-integrations/tree/main/skills/tinyfish-websearch) - Web search and page reading with TinyFish, plus multi-source research
- [tinyfish-io/tinyfish-web](https://github.com/tinyfish-io/tinyfish-web-agent-integrations/tree/main/skills/tinyfish-web) - Choose the right TinyFish tool: search, fetch, browser automation, monitors or datasets
- [Atomic-Mail/atomicmail](https://github.com/Atomic-Mail/atomic-mail-agentic/tree/main/integrations/skill/atomicmail) - Create an email inbox for an agent, read and send messages, and schedule meetings
- [mikrotik-mcp/mikrotik-mcp](https://github.com/mikrotik-mcp/mikrotik-mcp/tree/master/plugins/mikrotik-mcp/skills/mikrotik-mcp) - Select a MikroTik router, inspect its state and verify changes with the bundled MCP server
</details>

<details>
<summary><strong>Colecciones de Skills</strong></summary>

- [browser-act/skills](https://github.com/browser-act/skills) - 22 browser automation skills for structured data extraction
- [ckanner/agent-skills](https://github.com/ckanner/agent-skills) - Curated Claude Agent Skills collection
- [cuongducle/community-demand-prospecting-skill](https://github.com/cuongducle/community-demand-prospecting-skill) - Repo audit, market research, positioning, and community outreach planning
- [DougTrajano/pydantic-ai-skills](https://github.com/DougTrajano/pydantic-ai-skills) - Pydantic AI integration
- [gotalab/skillport](https://github.com/gotalab/skillport) - Skills distribution via CLI or MCP
- [karanb192/awesome-claude-skills](https://github.com/karanb192/awesome-claude-skills) - 50+ verified skills for Claude Code and Claude.ai
- [MoizIbnYousaf/ai-agent-skills](https://github.com/MoizIbnYousaf/ai-agent-skills) - SkillCreator.ai collection with CLI installer
- [OmidZamani/dspy-skills](https://github.com/OmidZamani/dspy-skills) - Skills for DSPy framework
- [sanjay3290/ai-skills](https://github.com/sanjay3290/ai-skills) - Google Workspace (Gmail, Chat, Calendar, Docs, Drive, Sheets, Slides), AI delegation (Jules, Manus, Deep Research), and database skills
- [uxuiprinciples/agent-skills](https://github.com/uxuiprinciples/agent-skills) - 5 UX/UI skills: evaluate interfaces against 168 research-backed principles
- [yshishenya/stitchflow](https://github.com/yshishenya/stitchflow) - Cross-agent UI design skill collection for turning briefs and mockups into screens, variants, HTML, and screenshots
- [KalarisLabs/research-agent-skills](https://github.com/KalarisLabs/research-agent-skills) - 280+ skills covering the full academic research lifecycle, from literature review to peer review
- [cbrock84/headcount](https://github.com/cbrock84/headcount) - Company-department skills (legal, finance, security, ops), each citing its governing source
- [laolaoshiren/claude-code-skills-zh](https://github.com/laolaoshiren/claude-code-skills-zh) - Curated Chinese Claude Code skills, agents and plugins collection
- [JasonColapietro/suede-creator-skills](https://github.com/JasonColapietro/suede-creator-skills) - 66 skills for SEO and GEO audits, conversion copy, code review and app shipping
- [nexscope-ai/nexscope-ecommerce-skills](https://github.com/nexscope-ai/nexscope-ecommerce-skills) - 127 portable ecommerce skills for marketplace research, keywords, sourcing, and listings
- [thedesignproject/agent-skills](https://github.com/thedesignproject/agent-skills) - Design-system and UI skills for designers working with AI agents
- [off-grid-ai/skills](https://github.com/off-grid-ai/skills) - 49 skills for real-app testing, design review, legacy codebases and deploys
- [dpearson2699/swift-ios-skills](https://github.com/dpearson2699/swift-ios-skills) - Skills for iOS 26+, Swift 6.2, SwiftUI, SwiftData, StoreKit, concurrency, and networking
- [finsilabs/awesome-ecommerce-skills](https://github.com/finsilabs/awesome-ecommerce-skills) - 82+ skills for ecommerce development: Shopify, WooCommerce, BigCommerce, Magento and headless setups
- [andreibesleaga/GABBE](https://github.com/andreibesleaga/GABBE) - Skills, templates and guides that take coding agents through a gated, spec-driven lifecycle
- [ai-driven-dev/framework](https://github.com/ai-driven-dev/framework) - French open-source framework that standardizes AI coding workflows on modern and legacy stacks
- [naheel0/dev-skills](https://github.com/naheel0/dev-skills) - Nine skills for writing, auditing and improving dev.to posts
- [Researchzy/Researchzy-academic-skills](https://github.com/Researchzy/Researchzy-academic-skills) - 41 academic research skills: paper search, full text, close reading, reviews, statistics, writing
- [ysskrishna/ai-agent-skills](https://github.com/ysskrishna/ai-agent-skills) - 17 thinking skills: five whys, pre-mortem, trade-offs, first principles, SWOT
- [HeshamFS/materials-simulation-skills](https://github.com/HeshamFS/materials-simulation-skills) - 24 agent skills for computational materials science, PDE numerics, V&V, and HPC workflows
- [signerlabs/shipswift-skills](https://github.com/signerlabs/shipswift-skills) - 86 SwiftUI skills for iOS apps: animations, Metal shaders, charts, components, backends
- [wedsamuel1230/embedded-engineering-skills](https://github.com/wedsamuel1230/embedded-engineering-skills) - 27 embedded engineering skills: bring-up, power, EMC, OTA, production test
- [faizkhairi/claude-code-blueprint](https://github.com/faizkhairi/claude-code-blueprint) - Claude Code skills for review, testing, deploys and session memory, with the hooks they use
- [wondelai/skills](https://github.com/wondelai/skills) - Wondel.ai Skills: 67 skills applying business, design and engineering books
</details>

---

- [sergebulaev/linkedin-skills](https://github.com/sergebulaev/linkedin-skills) - Social media marketing skills for 7 platforms: corpus-validated hooks, humanizer, audience insights
<!-- sync:directory:end -->

---

## Estándares de Calidad

Al evaluar o contribuir skills, fíjate en:

- **Instrucciones claras**: pasos sin ambigüedad y fáciles de ejecutar
- **Alcance adecuado**: la skill se centra en una tarea concreta, no en todo
- **Ejemplos que funcionan**: muestra un uso real, no solo teoría
- **Compromisos documentados**: es honesta sobre sus límites y casos especiales
- **Límite de tamaño**: SKILL.md con menos de 500 líneas para un rendimiento óptimo del agente
- **Probada**: verificada en el agente al que va dirigida

---

## Uso de Skills

### Uso de Skills en Claude.ai
1. Haz clic en el icono de skills de la interfaz de chat.
2. Añade skills del marketplace o sube skills personalizadas.
3. Claude activa automáticamente las skills relevantes según tu tarea.

### Uso de Skills en Google Antigravity

Antigravity admite dos tipos de skills:

- **Skills del espacio de trabajo**: específicas del proyecto, en `/.agent/skills/`
- **Skills globales**: para todo el usuario, en `~/.gemini/antigravity/skills`

Más detalles en la [documentación oficial](https://antigravity.google/docs/skills).

### Uso de Skills en Claude Code

```bash
mkdir -p ~/.claude/skills/
cp -r skill-name ~/.claude/skills/
```

Verifica los metadatos de la skill:
```bash
head ~/.claude/skills/skill-name/SKILL.md
```

La skill se carga automáticamente y se activa cuando es relevante.

### Uso de Skills en Codex

Usa la skill integrada `$skill-creator` de Codex, o instala manualmente:

```bash
$skill-installer linear
```

Reinicia Codex después de instalar una skill.

### Uso de Skills en Autohand Code

Autohand Code puede instalar directamente las skills del catálogo:

```bash
autohand --skill-install <skill-name>
autohand --skill-install <skill-name> --project
```

Para skills descargadas manualmente, coloca la carpeta completa de la skill donde Autohand Code las busca:

```text
~/.autohand/skills/skill-name/SKILL.md
<project>/.autohand/skills/skill-name/SKILL.md
```

Usa la ruta global para skills que quieras en todos tus proyectos, o la ruta del proyecto cuando una skill solo deba aplicarse al espacio de trabajo actual.

### Uso de Skills en VS Code / GitHub Copilot

Las skills se guardan en directorios con un archivo `SKILL.md`:

- `.github/skills/` — Ubicación recomendada para todas las skills nuevas
- `.claude/skills/` — Ubicación heredada, también compatible

**Estructura de SKILL.md:**
- `name` (obligatorio): identificador único en minúsculas, con guiones en lugar de espacios
- `description` (obligatorio): qué hace la skill y cuándo debe usarla el agente
- Cuerpo en Markdown con instrucciones, ejemplos y pautas

### Uso de servidores MCP (Claude Desktop)

Edita tu archivo de configuración:
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/Users/username/Desktop"]
    }
  }
}
```

---

## Creación de Skills

Las skills son paquetes de instrucciones que le indican al agente cómo realizar tareas concretas. No son código ejecutable.

### Estructura de una Skill

```
skill-name/
├── SKILL.md          # Required: Instructions and metadata
├── scripts/          # Optional: Helper scripts
├── templates/        # Optional: Document templates
└── resources/        # Optional: Reference files
```

### Plantilla básica de SKILL.md

```markdown
---
name: my-skill-name
description: A clear description of what this skill does.
---

# My Skill Name

Detailed description of the skill's purpose.

## When to Use This Skill

- Use case 1
- Use case 2

## Instructions

[Detailed instructions for the agent on how to execute this skill]

## Examples

[Real-world examples]
```

### Ejemplo de servidor MCP (Python)

Para skills que necesitan conectarse a fuentes de datos externas:

```bash
pip install fastmcp
```

```python
from fastmcp import FastMCP

mcp = FastMCP("My Server")

@mcp.tool()
def hello_world(name: str = "World") -> str:
    """A simple tool that says hello."""
    return f"Hello, {name}!"

if __name__ == "__main__":
    mcp.run()
```

---

## Tutoriales y Guías Oficiales

### Especificación de Agent Skills
- [agentskills/agentskills](https://github.com/agentskills/agentskills) — Especificación abierta del formato `SKILL.md` y documentación de referencia

### Claude y Anthropic
- [Using skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude) — Guía oficial de inicio rápido
- [How to create custom skills](https://support.claude.com/en/articles/12512198-creating-custom-skills) — Guía paso a paso para crear skills
- [Claude Code Skills Documentation](https://code.claude.com/docs/en/skills) — Referencia oficial

### GitHub Copilot
- [About Agent Skills](https://docs.github.com/copilot/concepts/agents/about-agent-skills) — Documentación de GitHub
- [VS Code Agent Skills](https://code.visualstudio.com/docs/copilot/customization/agent-skills) — Integración con VS Code

### Model Context Protocol (MCP)
- [MCP Official Documentation](https://modelcontextprotocol.io/) — El estándar abierto
- [Build your first MCP Server](https://modelcontextprotocol.io/docs/first-server) — Guía de Python/TypeScript
- [MCP Server Examples](https://github.com/modelcontextprotocol/servers) — Implementaciones oficiales de servidores

---

## Tendencias y Capacidades (2026)

El ecosistema de agentes de IA ha pasado drásticamente de interfaces de chat reactivas a **sistemas autónomos orientados a objetivos** que ejecutan flujos de trabajo de varios pasos de extremo a extremo, un periodo a menudo llamado el "Salto del Agente".

### 1. Ejecución Autónoma
Los agentes modernos superan los modelos simples de "prompt-respuesta". Desglosan objetivos amplios en planes estratégicos de varios pasos, sopesando compensaciones y ejecutando secuencias de forma independiente.

### 2. Orquestación Multi-Agente
Las tareas complejas son gestionadas por equipos de agentes especializados (documentación, pruebas, código) coordinados por agentes "gerentes" que sintetizan entregables y resuelven conflictos.

---

## Preguntas Frecuentes

### ¿Qué son las Agent Skills?
Las Agent Skills son archivos de instrucciones que enseñan a los asistentes de IA a realizar tareas específicas. Solo se cargan cuando hacen falta, así la IA se mantiene rápida y centrada.

### ¿En qué se diferencian las Agent Skills del fine-tuning?
El fine-tuning cambia de forma permanente cómo piensa la IA (es caro y difícil de actualizar). Las Agent Skills son solo archivos de instrucciones: puedes actualizarlas, cambiarlas o compartirlas en cualquier momento sin tocar la IA.

### ¿Cuál es la diferencia entre Agent Skills y MCP?
Funcionan muy bien juntos:
- **Agent Skills** — enseñan a la IA *cómo* hacer algo (flujos de trabajo, buenas prácticas)
- **MCP** — permiten a la IA *acceder* a cosas (APIs, bases de datos, herramientas externas)

### ¿Qué herramientas de IA admiten Agent Skills?
Actualmente: **Claude** (Claude.ai y Claude Code), **GitHub Copilot**, **VS Code**, **Codex** (OpenAI), **Antigravity** (Google), **Gemini CLI**, **Kiro**, **Junie** y **Autohand Code**. El ecosistema crece rápidamente.

### ¿Las Agent Skills ejecutan código?
No. Las skills son solo instrucciones de texto: la IA las lee y las sigue como una receta. Si necesitas ejecutar código real, usa servidores MCP junto con las skills.

### ¿Cómo creo mi primera Agent Skill?
1. Crea un archivo `SKILL.md` con un nombre y una descripción al principio
2. Escribe instrucciones claras, paso a paso
3. Colócalo en tu carpeta `.github/skills/` o `.claude/skills/`
4. ¡Pruébalo!

Guía completa: [How to create custom skills](https://support.claude.com/en/articles/12512198-creating-custom-skills)

### No soy desarrollador, ¿puedo usar skills igualmente?
Sí. Las skills son archivos de instrucciones en lenguaje natural, no código. Solo necesitas un asistente de IA (como Claude.ai); no hace falta terminal, cuenta de GitHub ni conocimientos técnicos. Pega la URL de una skill en tu chat con la IA y empieza a usarla.

### ¿Las skills son gratuitas?
Las skills en sí son archivos de texto gratuitos: puedes descargar y usar cualquiera de esta lista sin coste. Sí necesitas una suscripción de IA (por ejemplo, Claude Pro o GitHub Copilot) para usarlas, ya que es la IA quien las lee y las sigue.

### ¿Cómo sé si una skill es segura?
Cada skill de esta lista es un repositorio público de GitHub: puedes leer las instrucciones completas antes de cargar nada. Revisa las estrellas del repositorio, la fecha de la última actualización y el README. Las skills son texto plano: no contienen código ejecutable que pueda correr en tu equipo.

---

## Listas Awesome Relacionadas

---

<!-- sync:related:start -->
- [awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) - Curated list of skills and tools for Claude Code.
- [awesome-design-md](https://github.com/VoltAgent/awesome-design-md) - Estándares y herramientas para el protocolo DESIGN.md.
- [awesome-openclaw-skills](https://github.com/VoltAgent/awesome-openclaw-skills) - Habilidades de agente de código abierto para OpenClaw.
- [awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) - Una colección de servidores de Model Context Protocol (MCP).
- [awesome-agentic-ai](https://github.com/adriannoes/awesome-agentic-ai) - Learning hub of agent skills, prompts, notebooks, and papers for product builders.
- [awesome-agent-skills (VoltAgent)](https://github.com/VoltAgent/awesome-agent-skills) - Large curated list of agent skills from official teams and the community.
<!-- sync:related:end -->

---

## Contribuir

Las contribuciones son bienvenidas. Consulta **[CONTRIBUTING.md](CONTRIBUTING.md)** para ver las pautas completas. **¿Envías con un agente de IA? Haz que lea primero [AGENTS.md](AGENTS.md).**

Resumen:
- Solo se listan repositorios públicos de GitHub que contengan un `SKILL.md`
- El repositorio debe tener al menos 20 estrellas y más de 14 días de antigüedad
- Añade una línea al final de una categoría existente de Skills de la Comunidad en el `README.md` en inglés, sin cambiar nada más
- Sugiere skills con un pull request, no con un issue
- No se aceptan directorios, marketplaces, insignias ni enlaces promocionales

---

## Contacto

Preguntas, consultas de asociación o comentarios sobre este proyecto:

- LinkedIn: [Hailey Cheng (Cheng Hei Lam)](https://www.linkedin.com/in/heilcheng/)
- X / Twitter: [@haileyhmt](https://x.com/haileyhmt)
- Email: [haileycheng@proton.me](mailto:haileycheng@proton.me)

---

## Cita

Si usas estos patrones de skills en tu investigación o proyecto, cítalo así:

```bibtex
@misc{awesome-agent-skills,
  author = {Hailey Cheng (Cheng Hei Lam)},
  title = {Agent Skill Index},
  year = {2026},
  publisher = {GitHub},
  journal = {GitHub repository},
  howpublished = {\url{https://github.com/heilcheng/awesome-agent-skills}}
}
```

---

## Licencia

Licencia MIT - ver el archivo [LICENSE](LICENSE) para más detalles.
