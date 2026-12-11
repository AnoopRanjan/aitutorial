"""Self-contained Vercel Python WSGI entrypoint for /videos (JSON DB) & /api/*."""

from __future__ import annotations

import html
import json
import os
import re
import sys
from datetime import datetime, timezone
from functools import lru_cache
from http.server import BaseHTTPRequestHandler
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse

try:
    from flask import Flask, abort, jsonify, render_template_string, request, send_from_directory

    HAS_FLASK = True
except ImportError:
    HAS_FLASK = False

API_DIR = Path(__file__).resolve().parent
ROOT_DIR = API_DIR.parent
PUBLIC_DIR = ROOT_DIR / "public"
VIDEOS_DB_PATH = API_DIR / "videos.json"
if not VIDEOS_DB_PATH.exists():
    VIDEOS_DB_PATH = PUBLIC_DIR / "data" / "videos.json"

VALID_DIFFICULTIES = {"beginner", "intermediate", "advanced"}

NAV_GROUPS = [
    {
        "group": "Core Academy",
        "items": [
            {"label": "Home", "path": "/"},
            {"label": "Learning Roadmap", "path": "/roadmap"},
            {"label": "20-Stage Automated SDLC", "path": "/sdlc"},
        ],
    },
    {
        "group": "Cloud & AI Catalogues",
        "items": [
            {"label": "Microsoft Azure AI", "path": "/azure", "badge": "azure"},
            {"label": "Amazon AWS AI", "path": "/aws", "badge": "aws"},
            {"label": "Google Cloud AI", "path": "/gcp", "badge": "gcp"},
            {"label": "Independent AI Tools", "path": "/ai-tools", "badge": "ai_tools"},
        ],
    },
    {
        "group": "AI SDLC Engineering",
        "items": [
            {"label": "AI Frontend Development", "path": "/topics/ai-frontend-development"},
            {"label": "AI Backend Development", "path": "/topics/ai-backend-development"},
            {"label": "Database Automation", "path": "/topics/database-automation"},
            {"label": "Agentic AI", "path": "/topics/agentic-ai"},
            {"label": "Generative AI and RAG", "path": "/topics/generative-ai-and-rag"},
            {"label": "AI Testing Automation", "path": "/topics/ai-testing-automation"},
            {"label": "AI Cybersecurity", "path": "/topics/ai-cybersecurity"},
        ],
    },
    {
        "group": "Infra, DevOps & Architecture",
        "items": [
            {"label": "Infrastructure as Code", "path": "/topics/infrastructure-as-code"},
            {"label": "DevOps and CI/CD", "path": "/topics/devops-and-cicd"},
            {"label": "Cloud Deployment", "path": "/topics/cloud-deployment"},
            {"label": "Monitoring and AIOps", "path": "/topics/monitoring-and-aiops"},
            {"label": "Multi-Cloud Architecture", "path": "/topics/multi-cloud-architecture"},
            {"label": "Future Technologies", "path": "/future"},
        ],
    },
    {
        "group": "Practice, Certs & Reference",
        "items": [
            {"label": "Real-World Projects", "path": "/projects"},
            {"label": "Interview Preparation", "path": "/interview"},
            {"label": "Certification Roadmap", "path": "/certifications"},
            {"label": "Official Video Library", "path": "/videos"},
            {"label": "Cloud Service Comparison", "path": "/comparison"},
            {"label": "Quizzes & Assessments", "path": "/quiz"},
            {"label": "Glossary", "path": "/glossary"},
            {"label": "Verification & Readiness", "path": "/reports"},
        ],
    },
]

VIDEOS_HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="description" content="Official Embedded Training Video Library powered by Python Flask &amp; JSON URL storage." />
  <title>Official Video Library — AI Cloud Architecture &amp; Automation Academy</title>
  <link rel="icon" type="image/svg+xml" href="/images/favicon.svg" />
  <link rel="stylesheet" href="/css/style.css" />
  <script src="/js/app.js" defer></script>
  <script src="/js/progress.js" defer></script>
  <script src="/js/search.js" defer></script>
</head>
<body data-page="videos">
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
        {% for group in nav_groups %}
        <div class="nav-group">
          <div class="nav-group-title">{{ group.group }}</div>
          {% for item in group["items"] %}
          <a href="{{ item.path }}" class="nav-link {% if item.path == '/videos' %}active{% endif %}">
            <span>{{ item.label }}</span>
            {% if item.badge %}<span class="nav-dot {{ item.badge }}" aria-hidden="true"></span>{% endif %}
          </a>
          {% endfor %}
        </div>
        {% endfor %}
      </nav>
    </aside>

    <div class="main-column">
      <header class="topbar">
        <div class="topbar-left">
          <button type="button" class="menu-toggle" id="menu-toggle-btn" aria-label="Toggle navigation menu">☰ Menu</button>
          <div class="global-search-wrap">
            <label for="global-search-input" class="sr-only">Search services, SDLC stages, projects, and glossary</label>
            <input id="global-search-input" type="search" class="global-search-input" placeholder="Search Azure, AWS, GCP, AI tools, SDLC, projects... (press /)" autocomplete="off" />
            <div class="search-results-dropdown" id="global-search-results" role="region" aria-label="Search results"></div>
          </div>
        </div>
        <div class="topbar-actions">
          <span class="pill-stat hide-mobile">✓ <span id="topbar-completed-count">0</span> Completed</span>
          <span class="pill-stat hide-mobile">★ <span id="topbar-bookmark-count">0</span> Saved</span>
          <button type="button" class="btn btn-outline btn-sm" id="theme-toggle-btn">🌙 Dark Mode</button>
        </div>
      </header>

      <main class="page-content" id="main-content">
        <section class="hero-card" style="padding:1.65rem 1.85rem;">
          <div class="badge-row" style="margin-bottom:0.6rem;">
            <span class="badge badge-ai_tools">Fresher → AI Forward Deployed Engineer</span>
            <span class="badge badge-ga">Python Flask + JSON DB (api/videos.json)</span>
            <span class="badge badge-neutral">{{ videos|length }} Verified Courses</span>
          </div>
          <h1 class="hero-title" style="font-size:1.85rem;">Step-by-Step Official AI Engineering Video Library</h1>
          <p class="hero-subtitle" style="margin-bottom:0.85rem;">
            Follow Steps 1–7 in order to go from beginner to full-stack <strong>AI Forward Deployed Engineer</strong>—automating Frontend creation, Python Backend APIs, Agentic AI/MCP, <strong>SonarQube code smell &amp; compatibility checks</strong>, Playwright E2E, CI/CD, and AIOps observability.
          </p>
          <div style="display:flex;flex-wrap:wrap;gap:0.45rem;">
            <a href="/videos" class="btn btn-sm {% if selected_step == 'all' %}btn-primary{% else %}btn-outline{% endif %}">All 7 Steps</a>
            {% for num, label in step_options %}
            <a href="/videos?step={{ num }}" class="btn btn-sm {% if selected_step == num|string %}btn-primary{% else %}btn-outline{% endif %}">{{ label }}</a>
            {% endfor %}
          </div>
        </section>

        <form class="filter-bar" method="get" action="/videos">
          <input type="search" name="q" value="{{ query }}" class="filter-input" placeholder="Search video title, SonarQube, Playwright, Frontend, CI/CD..." aria-label="Search videos" />
          <select name="step" class="filter-select" aria-label="Step filter">
            <option value="all" {% if selected_step == 'all' %}selected{% endif %}>All 7 Steps</option>
            {% for num, label in step_options %}
            <option value="{{ num }}" {% if selected_step == num|string %}selected{% endif %}>{{ label }}</option>
            {% endfor %}
          </select>
          <select name="provider" class="filter-select" aria-label="Provider filter">
            <option value="all" {% if selected_provider == 'all' %}selected{% endif %}>All Providers</option>
            <option value="azure" {% if selected_provider == 'azure' %}selected{% endif %}>Microsoft Azure</option>
            <option value="aws" {% if selected_provider == 'aws' %}selected{% endif %}>Amazon AWS</option>
            <option value="gcp" {% if selected_provider == 'gcp' %}selected{% endif %}>Google Cloud</option>
            <option value="ai_tools" {% if selected_provider == 'ai_tools' %}selected{% endif %}>Independent AI &amp; DevOps</option>
          </select>
          <select name="category" class="filter-select" aria-label="Category filter">
            <option value="all" {% if selected_category == 'all' %}selected{% endif %}>All Categories</option>
            {% for cat in categories %}
            <option value="{{ cat }}" {% if selected_category|lower == cat|lower %}selected{% endif %}>{{ cat }}</option>
            {% endfor %}
          </select>
          <select name="difficulty" class="filter-select" aria-label="Difficulty filter">
            <option value="all" {% if selected_difficulty == 'all' %}selected{% endif %}>All Levels</option>
            <option value="beginner" {% if selected_difficulty == 'beginner' %}selected{% endif %}>Beginner</option>
            <option value="intermediate" {% if selected_difficulty == 'intermediate' %}selected{% endif %}>Intermediate</option>
            <option value="advanced" {% if selected_difficulty == 'advanced' %}selected{% endif %}>Advanced</option>
          </select>
          <button type="submit" class="btn btn-primary btn-sm">Filter</button>
          <a href="/videos" class="btn btn-outline btn-sm">Reset</a>
        </form>

        <div class="grid grid-3">
          {% for video in videos %}
          <article class="card card-{{ video.provider }}">
            {% if video.video_available and video.youtube_id %}
            <div class="video-frame-wrap" style="margin-bottom:0.8rem;">
              <iframe
                src="https://www.youtube-nocookie.com/embed/{{ video.youtube_id }}"
                title="{{ video.title }}"
                loading="lazy"
                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                allowfullscreen
              ></iframe>
            </div>
            {% else %}
            <div class="video-unavailable" style="margin-bottom:0.8rem;">
              <span class="badge badge-preview" style="margin-bottom:0.4rem;">Video Unavailable for Embed</span>
              <p style="margin:0;font-size:0.84rem;color:var(--text-secondary);">Open the official channel or documentation link directly.</p>
            </div>
            {% endif %}
            <div class="badge-row" style="margin-bottom:0.45rem;">
              {% if video.step_label %}<span class="badge badge-ga">{{ video.step_label }}</span>{% endif %}
              <span class="badge badge-{{ video.provider }}">{{ video.channel }}</span>
              <span class="badge badge-neutral">{{ video.difficulty|capitalize }}</span>
            </div>
            <h2 style="margin:0 0 0.35rem;font-size:1.02rem;">{{ video.title }}</h2>
            {% if video.learning_goal %}
            <p style="margin:0 0 0.45rem;font-size:0.85rem;color:var(--text-secondary);">{{ video.learning_goal }}</p>
            {% endif %}
            <p style="margin:0 0 0.55rem;font-size:0.8rem;color:var(--text-muted);">
              <strong>Tool:</strong> {{ video.technology }} • <strong>Duration:</strong> {{ video.duration or 'Official Video' }}
            </p>
            <a href="{{ video.official_url }}" target="_blank" rel="noopener noreferrer" class="btn btn-outline btn-sm">Watch on YouTube ↗</a>
          </article>
          {% endfor %}
        </div>
      </main>

      <footer class="site-footer">
        <div><strong>AI Cloud Architecture &amp; Automation Academy</strong> — From Idea to Production</div>
        <div style="display:flex;gap:1rem;flex-wrap:wrap;">
          <a href="/">Home</a>
          <a href="/sdlc">20-Stage SDLC</a>
          <a href="/comparison">Multi-Cloud Comparison</a>
          <a href="/api/videos">Videos JSON API</a>
        </div>
      </footer>
    </div>
  </div>
</body>
</html>
"""


def extract_youtube_id(url_or_id: str | None) -> str | None:
    """Extract an 11-character YouTube video ID from a URL or raw ID."""
    if not url_or_id:
        return None
    raw = str(url_or_id).strip()
    if re.fullmatch(r"[A-Za-z0-9_-]{11}", raw):
        return raw
    parsed = urlparse(raw)
    host = parsed.netloc.lower()
    if host in {"youtu.be", "www.youtu.be"}:
        candidate = parsed.path.lstrip("/").split("/")[0]
        return candidate if re.fullmatch(r"[A-Za-z0-9_-]{11}", candidate) else None
    if "youtube.com" in host or "youtube-nocookie.com" in host:
        if parsed.path == "/watch":
            vid = parse_qs(parsed.query).get("v", [""])[0]
            return vid if re.fullmatch(r"[A-Za-z0-9_-]{11}", vid) else None
        for prefix in ("/embed/", "/shorts/", "/live/"):
            if parsed.path.startswith(prefix):
                candidate = parsed.path[len(prefix) :].split("/")[0]
                return candidate if re.fullmatch(r"[A-Za-z0-9_-]{11}", candidate) else None
    return None


@lru_cache(maxsize=4)
def load_videos_db() -> list[dict[str, Any]]:
    if not VIDEOS_DB_PATH.exists():
        return []
    with VIDEOS_DB_PATH.open("r", encoding="utf-8") as handle:
        items = json.load(handle)
    normalized: list[dict[str, Any]] = []
    for item in items if isinstance(items, list) else []:
        rec = dict(item)
        if not rec.get("youtube_id") and rec.get("official_url"):
            rec["youtube_id"] = extract_youtube_id(rec["official_url"])
        normalized.append(rec)
    return normalized


def filter_videos(
    *,
    provider: str = "all",
    category: str = "all",
    difficulty: str = "all",
    step: str = "all",
    available_only: bool = False,
    q: str = "",
) -> list[dict[str, Any]]:
    items = load_videos_db()
    if step and step.strip().lower() != "all":
        try:
            step_int = int(step.strip())
            items = [v for v in items if v.get("step_number") == step_int]
        except ValueError:
            pass
    if provider and provider.strip().lower() != "all":
        p = provider.strip().lower()
        items = [v for v in items if str(v.get("provider", "")).lower() == p]
    if category and category.strip().lower() != "all":
        c = category.strip().lower()
        items = [v for v in items if str(v.get("category", "")).lower() == c]
    if difficulty and difficulty.strip().lower() != "all":
        d = difficulty.strip().lower()
        if d in VALID_DIFFICULTIES:
            items = [v for v in items if str(v.get("difficulty", "")).lower() == d]
    if available_only:
        items = [v for v in items if v.get("video_available") is True]
    if q and q.strip():
        ql = q.strip().lower()
        items = [
            v
            for v in items
            if ql
            in f"{v.get('title', '')} {v.get('channel', '')} {v.get('technology', '')} {v.get('learning_goal', '')} {v.get('step_label', '')}".lower()
        ]
    return sorted(items, key=lambda v: v.get("step_number", 99))


def create_app() -> Flask:
    running_on_vercel = bool(os.environ.get("VERCEL"))
    if not running_on_vercel and PUBLIC_DIR.exists():
        flask_app = Flask(__name__, static_folder=str(PUBLIC_DIR), static_url_path="")
    else:
        flask_app = Flask(__name__)
    flask_app.config["JSON_SORT_KEYS"] = False

    @flask_app.after_request
    def apply_security_headers(response):
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
        response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        response.headers.setdefault("Permissions-Policy", "camera=(), microphone=(), geolocation=()")
        response.headers.setdefault(
            "Content-Security-Policy",
            (
                "default-src 'self'; "
                "script-src 'self' https://cdn.jsdelivr.net; "
                "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
                "font-src 'self' https://fonts.gstatic.com data:; "
                "img-src 'self' https://i.ytimg.com data:; "
                "frame-src 'self' https://www.youtube-nocookie.com https://www.youtube.com; "
                "connect-src 'self'; "
                "base-uri 'self'; "
                "form-action 'self';"
            ),
        )
        return response

    @flask_app.route("/videos")
    @flask_app.route("/api/index")
    def videos_page():
        if not running_on_vercel and PUBLIC_DIR.exists() and (PUBLIC_DIR / "videos.html").exists():
            return send_from_directory(PUBLIC_DIR, "videos.html")
        provider = request.args.get("provider", "all")
        category = request.args.get("category", "all")
        difficulty = request.args.get("difficulty", "all")
        step = request.args.get("step", "all")
        q = request.args.get("q", "")
        all_videos = load_videos_db()
        categories = sorted({v.get("category", "") for v in all_videos if v.get("category")})
        step_options = sorted(
            {(v.get("step_number"), v.get("step_label")) for v in all_videos if v.get("step_number") and v.get("step_label")},
            key=lambda pair: pair[0],
        )
        filtered = filter_videos(provider=provider, category=category, difficulty=difficulty, step=step, q=q)
        return render_template_string(
            VIDEOS_HTML_TEMPLATE,
            nav_groups=NAV_GROUPS,
            videos=filtered,
            categories=categories,
            step_options=step_options,
            selected_step=step,
            selected_provider=provider,
            selected_category=category,
            selected_difficulty=difficulty,
            query=q,
        )

    @flask_app.route("/api/health", methods=["GET"])
    def api_health():
        videos = load_videos_db()
        return jsonify(
            {
                "status": "healthy",
                "service": "AI Cloud Architecture & Automation Academy — Python Video Service",
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "serverless_compatible": True,
                "videos_count": len(videos),
            }
        )

    @flask_app.route("/api/videos", methods=["GET"])
    def api_videos():
        provider = request.args.get("provider", "all")
        category = request.args.get("category", "all")
        difficulty = request.args.get("difficulty", "all")
        step = request.args.get("step", "all")
        available_only = request.args.get("available_only", "false").lower() == "true"
        q = request.args.get("q", "")
        try:
            page = int(request.args.get("page", "1") or "1")
            per_page = int(request.args.get("per_page", "50") or "50")
        except ValueError:
            return jsonify({"error": "Validation Error", "message": "page and per_page must be integers."}), 400
        if page < 1 or per_page < 1 or per_page > 100:
            return jsonify({"error": "Validation Error", "message": "Invalid pagination bounds."}), 400
        if difficulty.strip().lower() not in VALID_DIFFICULTIES | {"all"}:
            return jsonify({"error": "Validation Error", "message": "Invalid difficulty filter."}), 400

        items = filter_videos(
            provider=provider,
            category=category,
            difficulty=difficulty,
            step=step,
            available_only=available_only,
            q=q,
        )
        total = len(items)
        total_pages = max(1, (total + per_page - 1) // per_page)
        start = (page - 1) * per_page
        return jsonify(
            {
                "items": items[start : start + per_page],
                "pagination": {
                    "page": page,
                    "per_page": per_page,
                    "total": total,
                    "total_pages": total_pages,
                    "has_next": page < total_pages,
                    "has_prev": page > 1,
                },
            }
        )

    @flask_app.route("/api/videos/parse", methods=["POST"])
    def api_videos_parse():
        payload = request.get_json(silent=True) or {}
        url = payload.get("youtube_url", "")
        yt_id = extract_youtube_id(url)
        if not yt_id:
            return jsonify({"error": "Validation Error", "message": "Provide a valid YouTube URL or 11-char video ID."}), 400
        return jsonify(
            {
                "youtube_id": yt_id,
                "official_url": f"https://www.youtube.com/watch?v={yt_id}",
                "embed_url": f"https://www.youtube-nocookie.com/embed/{yt_id}",
            }
        )

    # Optionally attach full local static & catalogue APIs when running locally (skip on Vercel)
    if not running_on_vercel:
        if str(ROOT_DIR) not in sys.path:
            sys.path.insert(0, str(ROOT_DIR))
        try:
            from app import routes as full_routes

            for rule_path, html_name in full_routes.STATIC_PAGE_MAP.items():
                if PUBLIC_DIR.exists() and (PUBLIC_DIR / html_name).exists():
                    endpoint = f"static_page_{html_name}"
                    flask_app.add_url_rule(
                        rule_path,
                        endpoint=endpoint,
                        view_func=lambda fn=html_name: send_from_directory(PUBLIC_DIR, fn),
                    )
            if PUBLIC_DIR.exists():
                flask_app.add_url_rule("/service/<service_id>", view_func=full_routes.service_detail)
                flask_app.add_url_rule("/topics/<slug>", view_func=full_routes.topic_detail)

            flask_app.add_url_rule("/api/services", view_func=full_routes.api_services)
            flask_app.add_url_rule("/api/services/<provider>", view_func=full_routes.api_services_by_provider)
            flask_app.add_url_rule("/api/service/<service_id>", view_func=full_routes.api_service_detail)
            flask_app.add_url_rule("/api/projects", view_func=full_routes.api_projects)
            flask_app.add_url_rule("/api/search", view_func=full_routes.api_search)
            flask_app.add_url_rule("/api/roadmap", view_func=full_routes.api_roadmap)
            flask_app.add_url_rule("/api/compare", view_func=full_routes.api_compare)
            flask_app.add_url_rule("/api/quiz", view_func=full_routes.api_quiz)
            flask_app.add_url_rule("/api/quiz/submit", view_func=full_routes.api_quiz_submit, methods=["POST"])

            from app.services import ValidationError

            @flask_app.errorhandler(ValidationError)
            def handle_val_err(err: ValidationError):
                return jsonify({"error": "Validation Error", "message": str(err)}), 400
        except Exception:
            pass

    @flask_app.errorhandler(404)
    def handle_404(err):
        if request.path.startswith("/api/"):
            return jsonify({"error": "Not Found", "message": "The requested API resource does not exist."}), 404
        if PUBLIC_DIR.exists() and (PUBLIC_DIR / "404.html").exists():
            return send_from_directory(PUBLIC_DIR, "404.html"), 404
        return "<h1>404 Page Not Found</h1>", 404

    return flask_app


def render_videos_stdlib(query_params: dict[str, list[str]]) -> str:
    """Zero-dependency HTML renderer for /videos if Flask is unavailable in Lambda."""
    provider = (query_params.get("provider") or ["all"])[0]
    category = (query_params.get("category") or ["all"])[0]
    difficulty = (query_params.get("difficulty") or ["all"])[0]
    step = (query_params.get("step") or ["all"])[0]
    q = (query_params.get("q") or [""])[0]
    videos = filter_videos(provider=provider, category=category, difficulty=difficulty, step=step, q=q)
    cards = []
    for v in videos:
        yid = html.escape(str(v.get("youtube_id") or ""))
        title = html.escape(str(v.get("title") or ""))
        chan = html.escape(str(v.get("channel") or ""))
        step_lbl = html.escape(str(v.get("step_label") or ""))
        goal = html.escape(str(v.get("learning_goal") or ""))
        url = html.escape(str(v.get("official_url") or "#"))
        cards.append(
            f'<article class="card card-{html.escape(str(v.get("provider") or "ai_tools"))}">'
            f'<div class="video-frame-wrap" style="margin-bottom:0.8rem;">'
            f'<iframe src="https://www.youtube-nocookie.com/embed/{yid}" title="{title}" loading="lazy" allowfullscreen></iframe></div>'
            f'<div class="badge-row" style="margin-bottom:0.45rem;"><span class="badge badge-ga">{step_lbl}</span>'
            f'<span class="badge badge-neutral">{chan}</span></div>'
            f'<h2 style="margin:0 0 0.35rem;font-size:1.02rem;">{title}</h2>'
            f'<p style="margin:0 0 0.5rem;font-size:0.85rem;color:var(--text-secondary);">{goal}</p>'
            f'<a href="{url}" target="_blank" rel="noopener noreferrer" class="btn btn-outline btn-sm">Watch on YouTube ↗</a></article>'
        )
    return (
        '<!DOCTYPE html><html lang="en" data-theme="light"><head><meta charset="UTF-8" />'
        '<meta name="viewport" content="width=device-width, initial-scale=1.0" />'
        '<title>Official Video Library — AI Cloud Academy</title>'
        '<link rel="stylesheet" href="/css/style.css" /><script src="/js/app.js" defer></script></head>'
        '<body><main class="page-content"><section class="hero-card">'
        '<h1 class="hero-title">Step-by-Step Official AI Engineering Video Library</h1>'
        f'<p class="hero-subtitle">Loaded {len(videos)} verified videos from JSON DB (<code>api/videos.json</code>).</p>'
        '<a href="/" class="btn btn-primary btn-sm">Home</a></section>'
        f'<div class="grid grid-3">{"".join(cards)}</div></main></body></html>'
    )


if HAS_FLASK:
    app = create_app()
else:
    class handler(BaseHTTPRequestHandler):  # noqa: N801
        def do_GET(self):  # noqa: N802
            parsed = urlparse(self.path)
            qs = parse_qs(parsed.query)
            if parsed.path == "/api/health":
                payload = json.dumps({"status": "healthy", "mode": "stdlib-fallback", "videos_count": len(load_videos_db())}).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(payload)
                return
            if parsed.path == "/api/videos":
                items = filter_videos(
                    provider=(qs.get("provider") or ["all"])[0],
                    category=(qs.get("category") or ["all"])[0],
                    difficulty=(qs.get("difficulty") or ["all"])[0],
                    step=(qs.get("step") or ["all"])[0],
                    q=(qs.get("q") or [""])[0],
                )
                payload = json.dumps({"items": items, "pagination": {"total": len(items)}}).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(payload)
                return
            body = render_videos_stdlib(qs).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(body)

if __name__ == "__main__" and HAS_FLASK:
    port = int(os.environ.get("PORT", "5000"))
    debug = os.environ.get("FLASK_ENV", "production") == "development"
    app.run(host="127.0.0.1", port=port, debug=debug)
