# AI Cloud Architecture & Automation Academy

**From Idea to Production — Master the Future of AI-Powered Software Engineering**

A light-first, responsive educational web platform built with **Python 3 / Flask**, **Jinja2**, **HTML5 / CSS3 / ES6+**, **Chart.js**, **Mermaid.js**, and structured **JSON** study modules—engineered for stateless serverless deployment on **Vercel**.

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
