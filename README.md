# Bridge AI Kit

A portable set of markdown files for building a **Next.js dashboard that proxies to Adobe Partners APIs** — the same architecture as Bridge. Use this kit with Claude Code or follow the files manually.

## What you get

By the end of this kit you will have a running service at `https://localhost.corp.adobe.com:9000` with:

- Next.js 15 + TypeScript (pages router)
- Adobe IMS authentication (server-to-server + browser login)
- React Spectrum S2 UI components
- TanStack Query for data fetching and caching
- MVC architecture: models (Zod), controllers (fetch + logging), API routes (thin handlers), hooks
- Structured logging with Pino
- HTTPS dev server with self-signed certs

## Prerequisites

- **Node.js 18+** (`node --version`)
- **Adobe Developer Console access** — you need OAuth credentials for IMS and API keys for the Partners API
- **macOS or Linux** (Windows requires extra steps for certs)
- **Google Chrome** (handles self-signed cert warnings most cleanly)

## How to use this kit

### Option A — With Claude Code (recommended)

Open a new project folder in Claude Code and tell it:

> "I want to build a Next.js service that proxies to Adobe Partners APIs. Use the files in this ai-kit/ directory as your reference — start with 01-scaffold.md and work through them in order."

Claude will scaffold the project, set up auth, and help you add API integrations step by step.

### Option B — Manual

Read and follow each file in order:

| File | What it covers |
|---|---|
| `01-scaffold.md` | Create the project, install dependencies, set up folder structure and Next.js config |
| `02-architecture.md` | Understand the MVC pattern and request flow before writing any code |
| `03-core-utils.md` | Copy-paste all shared utilities (ApiError, logger, constants, helpers) |
| `04-auth-setup.md` | Set up Adobe IMS authentication and React Contexts |
| `05-integrate-api.md` | End-to-end template for adding any Adobe Partners API resource |
| `06-environment.md` | Configure environment variables, HTTPS certs, and local hosts entry |

## Prompts for Claude Code

Once you have the project running, these prompts work well with the kit loaded:

- "Use ai-kit/05-integrate-api.md and help me add a [subscriptions / orders / resellers] API"
- "Use ai-kit/02-architecture.md to explain where [X logic] should live"
- "Set up the auth flow following ai-kit/04-auth-setup.md"
# AI-Kit
# AI-Kit
