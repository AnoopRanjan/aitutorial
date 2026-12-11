"""Generate all static HTML pages in public/ sharing one clean shell (only /videos uses Python)."""

from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app import NAV_GROUPS  # noqa: E402

PUBLIC_DIR = ROOT_DIR / "public"

STATIC_PAGES = [
    ("index.html", "home", "Home", "AI Cloud Architecture & Automation Academy — From Idea to Production", True, True, False),
    ("roadmap.html", "roadmap", "100-Hour Learning Roadmap", "Interactive 100-hour AI Cloud Architecture learning roadmap.", False, False, False),
    ("sdlc.html", "sdlc", "20-Stage Automated SDLC", "Complete 20-stage AI-automated SDLC with Human-in-the-Loop gates.", True, False, False),
    ("azure.html", "azure", "Microsoft Azure AI", "Verified Microsoft Azure AI, App, Data, and DevSecOps catalogue.", False, False, False),
    ("aws.html", "aws", "Amazon AWS AI", "Verified Amazon AWS Bedrock, AgentCore, Nova, Serverless, and DevOps catalogue.", False, False, False),
    ("gcp.html", "gcp", "Google Cloud AI", "Verified Google Cloud Vertex AI, Gemini, ADK, Cloud Run, and Data catalogue.", False, False, False),
    ("ai-tools.html", "ai_tools", "Independent AI Tools", "Independent AI Coding, Frontend, Models, Agent Frameworks, Vector DBs, Security & AIOps.", False, False, False),
    ("service.html", "service", "Service Study Card", "Detailed cloud and AI technology study card.", True, False, False),
    ("topic.html", "topic", "SDLC Engineering Module", "Beginner-friendly and enterprise architecture engineering guide.", True, False, False),
    ("future.html", "future", "Future Technologies", "29 emerging AI & cloud technologies classified by maturity.", False, False, False),
    ("projects.html", "projects", "Real-World Projects", "18 enterprise AI & cloud architecture project blueprints.", True, False, False),
    ("interview.html", "interview", "Interview Preparation", "Scenario-driven AI & Cloud Architect interview preparation.", False, False, False),
    ("certifications.html", "certifications", "Certification Roadmap", "Verified Azure, AWS, and Google Cloud certification paths.", False, False, False),
    ("comparison.html", "comparison", "Cloud Service Comparison", "21-category Multi-Cloud comparison matrix across Azure, AWS, GCP, and Independent tools.", False, False, False),
    ("videos.html", "videos", "Official Video Library", "Step-by-step official AI Cloud & Forward Deployed Engineer video courses.", False, False, False),
    ("quiz.html", "quiz", "Quizzes & Assessments", "Interactive assessments across cloud and AI architecture.", False, False, True),
    ("glossary.html", "glossary", "Glossary", "AI and Cloud Architecture terminology reference dictionary.", False, False, False),
    ("reports.html", "reports", "Verification & Readiness", "Content coverage and deployment readiness report.", False, False, False),
]


def render_sidebar_html() -> str:
    parts: list[str] = []
    for group in NAV_GROUPS:
        parts.append('<div class="nav-group">')
        parts.append(f'<div class="nav-group-title">{html.escape(group["group"])}</div>')
        for item in group["items"]:
            badge_html = (
                f'<span class="nav-dot {html.escape(item["badge"])}" aria-hidden="true"></span>'
                if item.get("badge")
                else ""
            )
            parts.append(
                f'<a href="{html.escape(item["path"])}" class="nav-link">'
                f'<span>{html.escape(item["label"])}</span>{badge_html}</a>'
            )
        parts.append("</div>")
    return "\n        ".join(parts)


def build_html_doc(
    *,
    page_key: str,
    title: str,
    description: str,
    use_mermaid: bool,
    use_chart: bool,
    use_quiz: bool,
) -> str:
    extra_head: list[str] = []
    if use_chart:
        extra_head.append('  <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.7/dist/chart.umd.min.js" defer></script>')
    if use_mermaid:
        extra_head.append('  <script src="https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js" defer></script>')
    if use_quiz:
        extra_head.append('  <script src="/js/quiz.js" defer></script>')
    extra_head.append('  <script src="/js/pages.js" defer></script>')

    head_block = "\n".join(extra_head)
    sidebar_html = render_sidebar_html()

    return f"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="description" content="{html.escape(description)}" />
  <title>{html.escape(title)} — AI Cloud Architecture &amp; Automation Academy</title>
  <link rel="icon" type="image/svg+xml" href="/images/favicon.svg" />
  <link rel="stylesheet" href="/css/style.css" />
  <script src="/js/app.js" defer></script>
  <script src="/js/progress.js" defer></script>
  <script src="/js/search.js" defer></script>
{head_block}
</head>
<body data-page="{html.escape(page_key)}">
  <div class="sidebar-backdrop" id="sidebar-backdrop" aria-hidden="true"></div>
  <div class="app-shell">
    <aside class="sidebar" id="academy-sidebar" aria-label="Primary Navigation">
      <div class="sidebar-header">
        <a href="/" class="brand-link">
          <img src="/images/favicon.svg" alt="" class="brand-logo" />
          <span>AI Cloud Academy</span>
        </a>
      </div>
      <nav class="sidebar-nav">
        {sidebar_html}
      </nav>
    </aside>

    <div class="main-column">
      <header class="topbar">
        <div class="topbar-left">
          <button type="button" class="menu-toggle" id="menu-toggle-btn" aria-label="Toggle navigation menu">☰ Menu</button>
          <div class="global-search-wrap">
            <label for="global-search-input" class="sr-only">Search services, SDLC stages, projects, and glossary</label>
            <input
              id="global-search-input"
              type="search"
              class="global-search-input"
              placeholder="Search Azure, AWS, GCP, AI tools, SDLC, projects... (press /)"
              autocomplete="off"
            />
            <div class="search-results-dropdown" id="global-search-results" role="region" aria-label="Search results"></div>
          </div>
        </div>
        <div class="topbar-actions">
          <span class="pill-stat hide-mobile" title="Completed modules stored in browser localStorage">
            ✓ <span id="topbar-completed-count">0</span> Completed
          </span>
          <span class="pill-stat hide-mobile" title="Bookmarked modules stored in browser localStorage">
            ★ <span id="topbar-bookmark-count">0</span> Saved
          </span>
          <button type="button" class="btn btn-outline btn-sm" id="theme-toggle-btn">
            🌙 Dark Mode
          </button>
        </div>
      </header>

      <main class="page-content" id="page-root">
        <section class="hero-card" style="padding:1.65rem 1.85rem;">
          <h1 class="hero-title" style="font-size:1.85rem;">{html.escape(title)}</h1>
          <p class="hero-subtitle" style="margin-bottom:0;">{html.escape(description)}</p>
        </section>
      </main>

      <footer class="site-footer">
        <div>
          <strong>AI Cloud Architecture &amp; Automation Academy</strong> — From Idea to Production — Master the Future of AI-Powered Software Engineering
        </div>
        <div style="display:flex;gap:1rem;flex-wrap:wrap;">
          <a href="/sdlc">20-Stage SDLC</a>
          <a href="/comparison">Multi-Cloud Comparison</a>
          <a href="/videos">Official Videos (Python)</a>
          <a href="/reports">Verification &amp; Readiness</a>
          <a href="/api/health">REST API Health</a>
        </div>
      </footer>
    </div>
  </div>
</body>
</html>
"""


def main() -> None:
    PUBLIC_DIR.mkdir(parents=True, exist_ok=True)
    for fname, key, title, desc, mermaid, chart, quiz in STATIC_PAGES:
        out = PUBLIC_DIR / fname
        out.write_text(
            build_html_doc(
                page_key=key,
                title=title,
                description=desc,
                use_mermaid=mermaid,
                use_chart=chart,
                use_quiz=quiz,
            ),
            encoding="utf-8",
        )
        print(f"Wrote public/{fname}")

    # Static 404 page for Vercel Edge CDN
    not_found_html = build_html_doc(
        page_key="not_found",
        title="Page Not Found (404)",
        description="The requested page could not be found. Return to Home or browse the Official Video Library.",
        use_mermaid=False,
        use_chart=False,
        use_quiz=False,
    ).replace(
        '<script src="/js/pages.js" defer></script>',
        "",
    )
    (PUBLIC_DIR / "404.html").write_text(not_found_html, encoding="utf-8")
    print("Wrote public/404.html")


if __name__ == "__main__":
    main()
