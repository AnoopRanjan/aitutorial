# AI Cloud Architecture & Automation Academy

**From Idea to Production — Master the Future of AI-Powered Software Engineering**

A light-first, responsive educational web platform built with **Python 3 / Flask**, **Jinja2**, **HTML5 / CSS3 / ES6+**, **Chart.js**, **Mermaid.js**, and structured **JSON** study modules—engineered for stateless serverless deployment on **Vercel**.

---

## What You Will Study (Complete Tutorial Curriculum)

Every module pairs **beginner-friendly explanations** with **enterprise solution architecture** guidance, verified product statuses (Generally Available, Public Preview, Deprecated, or Retired), code snippets, and architecture diagrams:

| Study Area | Coverage | What You Master |
| :--- | :--- | :--- |
| **100-Hour Learning Roadmap** | 11 structured tracks (`100 hrs`) | Cloud fundamentals (5h), GenAI (10h), AI Frontend (10h), Python Backend (10h), DB & APIs (5h), Azure AI (10h), AWS AI (10h), GCP AI (10h), Agentic AI & RAG (10h), DevSecOps & CI/CD (10h), Enterprise Deployment (10h) |
| **20-Stage Automated SDLC** | Stages `1–20` | End-to-end AI automation from business requirements, PRDs, and wireframes to Python REST APIs, SQL/pgvector schemas, OAuth/OIDC auth, RAG, agents, Pytest/Playwright, CodeQL/Trivy/Garak security, Terraform/Bicep IaC, GitHub Actions CI/CD, and AIOps incident triage—with mandatory **Human-in-the-Loop (HITL)** approval gates |
| **Microsoft Azure AI** | `67` verified services | Microsoft Foundry, Azure OpenAI, Foundry Agent Service (classic vs GA Responses API), Azure AI Search, Semantic Kernel, Microsoft Agent Framework, AutoGen, Container Apps, AKS, Microsoft Fabric vs Synapse, Azure Managed Redis, Entra ID, Key Vault, Defender, Sentinel, and Private Link |
| **Amazon AWS AI** | `69` verified services | Amazon Bedrock, AgentCore, Knowledge Bases, Guardrails, Amazon Nova, SageMaker Unified Studio, Amazon Q Developer/Business, Kiro, Strands Agents SDK, Lambda, Fargate, EKS, Aurora, DynamoDB, OpenSearch, Step Functions, CodePipeline, CDK, IAM, and Control Tower |
| **Google Cloud AI** | `67` verified services | Vertex AI, Gemini models, Google AI Studio, Agent Development Kit (ADK), Vertex AI Agent Engine, Vertex AI Search/Vector Search, Google Antigravity, Firebase Studio, Cloud Run, GKE, BigQuery, AlloyDB, Cloud Spanner, Cloud Build/Deploy, Cloud Armor, and VPC Service Controls |
| **Independent AI Tools** | `116` tools across `9` categories | Coding agents (Codex, Claude Code, Cursor, Windsurf, Cline, Aider, OpenHands, Roo Code retired notice), Frontend builders (Vercel v0, Lovable, Bolt.new, Figma Make), Models (OpenAI, Anthropic, Llama, Mistral, DeepSeek, Groq, Ollama, NVIDIA NIM), Agent frameworks (LangGraph, CrewAI, Pydantic AI, MCP, A2A), Vector DBs, Workflow tools (n8n, Dify, Temporal), Testing & Security (Playwright, Pytest, Promptfoo, Garak), DevOps, and Observability (LangSmith, Langfuse, Arize Phoenix, OpenTelemetry) |
| **12 SDLC Engineering Modules** | Deep-dive topic guides | Dedicated guides for AI Frontend, AI Backend, Database Automation, Agentic AI, GenAI & RAG, Testing Automation, AI Cybersecurity, Infrastructure as Code, DevOps & CI/CD, Cloud Deployment, Monitoring & AIOps, and Multi-Cloud Architecture |
| **Multi-Cloud Comparison** | `21` architecture categories | Side-by-side comparison of Azure, AWS, GCP, and independent tools highlighting real architectural differences rather than treating services as identical clones |
| **18 Real-World Projects** | End-to-end blueprints | Full-stack Python/Vercel apps, enterprise RAG chatbots, Bedrock/Gemini assistants, multi-cloud AI routers, document extraction pipelines, MCP/A2A agent teams, Terraform IaC, Playwright testing, and HITL approval workflows |
| **Future Technologies** | `29` technologies | Objective maturity classification distinguishing Generally Available, Public Preview, Experimental Research, and Future Predictions |
| **Certifications, Videos, Interview & Quizzes** | Career & verification tools | Current verified certifications (Azure `AI-901`, `AI-103`, `AZ-305`; AWS `AIF-C01`, `MLA-C02`, `SAA-C03`; GCP `GenAI Leader`, `PCA`, `PMLE`), **20** verified `youtube-nocookie.com` embeds, interview Q&A, glossary, and server-graded quizzes |

---

## Architecture & Data Flow Diagrams (DFD)

### 1. Level 0 Context DFD — External Entities & System Boundaries

```mermaid
flowchart LR
  Learner["Learner / Architect (Browser UI)"]
  LocalStore[("Browser localStorage (Theme, Bookmarks, Progress, Quiz Scores)")]
  VercelApp["AI Cloud Academy (Vercel Serverless Flask App)"]
  StudyData[("Bundled JSON Study Store (data/*.json)")]
  YouTube["YouTube No-Cookie Embeds & Official Vendor Docs"]

  Learner -->|"HTTPS GET / POST Requests (Search, Filters, Quiz Answers)"| VercelApp
  VercelApp -->|"HTML5 / Jinja2 Views, JSON APIs & CSP Headers"| Learner
  Learner <-->|"Persist Theme, Bookmarks & 100-hr Progress"| LocalStore
  StudyData -->|"Read-Only Cached JSON Load (lru_cache)"| VercelApp
  VercelApp -->|"Lazy-Loaded Embed URLs & Doc Links"| YouTube
```

### 2. Level 1 Application DFD — Serverless Request, Validation & Grading Flow

```mermaid
flowchart TD
  Client["Browser Client (Light/Dark UI + ES6+ Scripts)"] --> Edge["Vercel Edge & vercel.json Rewrites"]
  Edge --> WSGI["api/index.py (WSGI Entrypoint)"]
  WSGI --> Router["app/routes.py (25+ Web Routes & /api/* Blueprint)"]

  Router -->|"Page Render"| Templates["Jinja2 Templates + Static Assets (CSS/JS/SVG)"]
  Router -->|"API Query / Quiz Payload"| Validator["Server-Side Input Validation (Services & Bounds)"]

  Validator -->|"Invalid Input"| Err400["HTTP 400 / 404 JSON or Error Page"]
  Validator -->|"Valid Query"| ServiceLayer["app/services.py (Filter, Search, Paginate, Grade)"]
  ServiceLayer <-->|"Stateless Read"| DataJSON[("15 JSON Files (319 Services, 20 SDLC, 18 Projects)")]

  ServiceLayer -->|"POST /api/quiz/submit Result"| QuizResp["Graded Score & Explanations JSON"]
  Templates -->|"Response + CSP & Security Headers"| Client
  QuizResp -->|"Saved Locally in localStorage"| Client
```

### 3. Level 1 Curriculum DFD — 20-Stage AI-Automated SDLC & Human Gates

```mermaid
flowchart LR
  Req["Stages 1-3: Business Goals, PRDs & Solution Architecture"] --> Build["Stages 4-8: UI/UX, Frontend, Python API, SQL/pgvector & Auth"]
  Build --> AI["Stages 9-11: GenAI, Hybrid RAG & MCP/A2A Agents"]
  AI --> Verify["Stages 12-14: Pytest, Playwright, AI Review, CodeQL & Garak"]
  Verify --> GateSec{"Human Gate: Security, Auth & Schema Approval"}
  GateSec -->|"Approved"| Infra["Stages 15-17: Terraform/Bicep IaC, Git & GitHub Actions CI"]
  Infra --> GateProd{"Human Gate: Production Deploy & Destructive Infra"}
  GateProd -->|"Approved"| Ops["Stages 18-20: Cloud/Vercel Deploy, OpenTelemetry & AIOps Triage"]
```

---

## Key Capabilities

- **Light-First Design + Dark Mode Toggle**: Clean high-contrast light theme by default with instant Light/Dark switching (`localStorage`).
- **Cloud Provider Brand System**: Azure Blue (`#0078D4`), AWS Orange (`#FF9900`), Google Cloud multi-color palette, and Independent AI Purple (`#7C3AED`).
- **25+ Navigation Pages & Modules**:
  - Home & Interactive Learning Dashboard (`/`), 100-Hour Learning Roadmap (`/roadmap`), 20-Stage Automated SDLC (`/sdlc`)
  - Microsoft Azure AI (`/azure` — 67 services), Amazon AWS AI (`/aws` — 69 services), Google Cloud AI (`/gcp` — 67 services), Independent AI Tools (`/ai-tools` — 116 tools)
  - 12 SDLC Engineering Topic Pages (`/topics/<slug>`): Frontend, Backend, Database Automation, Agentic AI, Generative AI & RAG, Testing Automation, AI Cybersecurity, IaC, DevOps & CI/CD, Cloud Deployment, Monitoring & AIOps, Multi-Cloud Architecture
  - Future Technologies (`/future` — 29 technologies), 18 Real-World Projects (`/projects`), Interview Prep (`/interview`), Verified Certification Roadmap (`/certifications`), Official Embedded Video Library (`/videos`), 21-Category Multi-Cloud Comparison (`/comparison`), Server-Graded Quizzes (`/quiz`), Glossary (`/glossary`), and Coverage & Readiness Report (`/reports`)
- **Stateless REST APIs**:
  - `GET /api/health`
  - `GET /api/services` & `GET /api/services/<provider>`
  - `GET /api/service/<id>`
  - `GET /api/videos`, `GET /api/projects`, `GET /api/search`, `GET /api/roadmap`, `GET /api/compare`, `GET /api/quiz`, `POST /api/quiz/submit`
- **Zero Paid Keys / Zero Persistent Disk Writes**: Bookmarks, completed modules, quiz scores, and roadmap progress persist in browser `localStorage`.

---

## Project Structure

```text
ai-cloud-academy/
├── api/
│   └── index.py                # Vercel WSGI entrypoint exposing `app`
├── app/
│   ├── __init__.py             # Flask factory, CSP/security headers, 404/500 handlers
│   ├── routes.py               # Web page routes + REST API blueprint
│   └── services.py             # Stateless JSON loader, filtering, pagination, grading
├── data/                       # 15 structured JSON study files
├── docs/                       # Content verification & deployment readiness reports
├── scripts/                    # Data builders + validate_content.py & validate_links.py
├── static/                     # CSS, ES6+ JS (app, search, progress, quiz), SVG icon
├── templates/                  # Jinja2 HTML templates + custom 404/500 pages
├── tests/                      # Pytest route, API, and schema integrity suites
├── .github/workflows/ci.yml    # GitHub Actions CI pipeline
├── .vercelignore               # Excludes tests/docs/cache from Lambda bundle
├── pytest.ini
├── ruff.toml
├── requirements.txt
└── vercel.json
```

---

## Local Execution

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate

pip install -r requirements-dev.txt
python scripts/validate_content.py
python scripts/validate_links.py
pytest -v
python api/index.py
```

Open `http://127.0.0.1:5000` in your browser.

---

## Git & GitHub Setup

```bash
git init
git add .
git commit -m "Initial AI Cloud Academy application"
git branch -M main
```

When you have created your GitHub repository, connect and push (after reviewing and approving):

```bash
git remote add origin https://github.com/<your-org-or-username>/<your-repo-name>.git
git push -u origin main
```

---

## Vercel Serverless Deployment

This project exposes `app` in `api/index.py` and routes all traffic via `vercel.json` rewrites.

### Option A: Vercel GitHub Integration (Recommended)
1. Connect your GitHub repository in the Vercel Dashboard.
2. Vercel automatically detects the Python Flask entrypoint (`api/index.py`), installs `requirements.txt`, creates PR Preview URLs, and deploys `main` to production.

### Option B: Vercel CLI
```bash
npm install -g vercel
vercel login
vercel
vercel --prod
```
