"""Flask application factory for the Python Video Library (/videos) & REST API (/api/*)."""

from __future__ import annotations

from pathlib import Path

from flask import Flask, jsonify, render_template, request

ROOT_DIR = Path(__file__).resolve().parent.parent

NAV_GROUPS = [
    {
        "group": "Core Academy",
        "items": [
            {"label": "Home", "path": "/", "icon": "home"},
            {"label": "Learning Roadmap", "path": "/roadmap", "icon": "map"},
            {"label": "20-Stage Automated SDLC", "path": "/sdlc", "icon": "workflow"},
        ],
    },
    {
        "group": "Cloud & AI Catalogues",
        "items": [
            {"label": "Microsoft Azure AI", "path": "/azure", "icon": "cloud", "badge": "azure"},
            {"label": "Amazon AWS AI", "path": "/aws", "icon": "cloud", "badge": "aws"},
            {"label": "Google Cloud AI", "path": "/gcp", "icon": "cloud", "badge": "gcp"},
            {"label": "Independent AI Tools", "path": "/ai-tools", "icon": "cpu", "badge": "ai_tools"},
        ],
    },
    {
        "group": "AI SDLC Engineering",
        "items": [
            {"label": "AI Frontend Development", "path": "/topics/ai-frontend-development", "icon": "layout"},
            {"label": "AI Backend Development", "path": "/topics/ai-backend-development", "icon": "server"},
            {"label": "Database Automation", "path": "/topics/database-automation", "icon": "database"},
            {"label": "Agentic AI", "path": "/topics/agentic-ai", "icon": "bot"},
            {"label": "Generative AI and RAG", "path": "/topics/generative-ai-and-rag", "icon": "sparkles"},
            {"label": "AI Testing Automation", "path": "/topics/ai-testing-automation", "icon": "check-circle"},
            {"label": "AI Cybersecurity", "path": "/topics/ai-cybersecurity", "icon": "shield"},
        ],
    },
    {
        "group": "Infra, DevOps & Architecture",
        "items": [
            {"label": "Infrastructure as Code", "path": "/topics/infrastructure-as-code", "icon": "layers"},
            {"label": "DevOps and CI/CD", "path": "/topics/devops-and-cicd", "icon": "git-branch"},
            {"label": "Cloud Deployment", "path": "/topics/cloud-deployment", "icon": "rocket"},
            {"label": "Monitoring and AIOps", "path": "/topics/monitoring-and-aiops", "icon": "activity"},
            {"label": "Multi-Cloud Architecture", "path": "/topics/multi-cloud-architecture", "icon": "network"},
            {"label": "Future Technologies", "path": "/future", "icon": "compass"},
        ],
    },
    {
        "group": "Practice, Certs & Reference",
        "items": [
            {"label": "Real-World Projects", "path": "/projects", "icon": "folder-git"},
            {"label": "Interview Preparation", "path": "/interview", "icon": "message-square"},
            {"label": "Certification Roadmap", "path": "/certifications", "icon": "award"},
            {"label": "Official Video Library", "path": "/videos", "icon": "play-circle"},
            {"label": "Cloud Service Comparison", "path": "/comparison", "icon": "columns"},
            {"label": "Quizzes & Assessments", "path": "/quiz", "icon": "help-circle"},
            {"label": "Glossary", "path": "/glossary", "icon": "book-open"},
            {"label": "Verification & Readiness", "path": "/reports", "icon": "file-check"},
        ],
    },
]


def create_app() -> Flask:
    """Create and configure the Flask application."""
    app = Flask(
        __name__,
        template_folder=str(ROOT_DIR / "templates"),
        static_folder=str(ROOT_DIR / "public"),
        static_url_path="",
    )
    app.config["JSON_SORT_KEYS"] = False

    from .routes import api_bp, web_bp

    app.register_blueprint(web_bp)
    app.register_blueprint(api_bp, url_prefix="/api")

    @app.context_processor
    def inject_globals() -> dict:
        return {
            "app_name": "AI Cloud Architecture & Automation Academy",
            "app_tagline": "From Idea to Production — Master the Future of AI-Powered Software Engineering",
            "nav_groups": NAV_GROUPS,
            "current_path": request.path,
        }

    @app.after_request
    def apply_security_headers(response):
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
        response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        response.headers.setdefault(
            "Permissions-Policy",
            "camera=(), microphone=(), geolocation=()",
        )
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
        if request.path.startswith(("/css/", "/js/", "/images/", "/data/")):
            response.headers.setdefault("Cache-Control", "public, max-age=3600")
        return response

    @app.errorhandler(404)
    def handle_404(error):
        if request.path.startswith("/api/"):
            return jsonify({"error": "Not Found", "message": "The requested API resource does not exist."}), 404
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def handle_500(error):
        if request.path.startswith("/api/"):
            return jsonify({"error": "Internal Server Error", "message": "An unexpected server error occurred."}), 500
        return render_template("errors/500.html"), 500

    return app
