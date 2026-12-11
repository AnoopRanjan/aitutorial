"""Python Flask routes: /videos (Python page), /api/* REST endpoints, and local static public/ parity."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

from flask import Blueprint, abort, jsonify, render_template, request, send_from_directory

from . import services
from .services import ValidationError

ROOT_DIR = Path(__file__).resolve().parent.parent
PUBLIC_DIR = ROOT_DIR / "public"

web_bp = Blueprint("web", __name__)
api_bp = Blueprint("api", __name__)


def _parse_int(param_name: str, default: int) -> int:
    raw = request.args.get(param_name)
    if raw is None or raw == "":
        return default
    try:
        return int(raw)
    except ValueError as exc:
        raise ValidationError(f"Query parameter '{param_name}' must be an integer.") from exc


@api_bp.errorhandler(ValidationError)
def handle_validation_error(err: ValidationError):
    return jsonify({"error": "Validation Error", "message": str(err)}), 400


# ---------------------------------------------------------------------------
# Python-Rendered Video Page (/videos)
# ---------------------------------------------------------------------------


@web_bp.route("/videos")
def videos():
    if (PUBLIC_DIR / "videos.html").exists():
        return send_from_directory(PUBLIC_DIR, "videos.html")
    provider = request.args.get("provider", "all")
    category = request.args.get("category", "all")
    difficulty = request.args.get("difficulty", "all")
    q = request.args.get("q", "")
    all_videos = services.get_videos()
    categories = sorted({v.get("category", "") for v in all_videos if v.get("category")})
    try:
        filtered = services.get_videos(
            provider=provider, category=category, difficulty=difficulty, q=q
        )
    except ValidationError:
        filtered = all_videos
    return render_template(
        "videos.html",
        videos=filtered,
        categories=categories,
        selected_provider=provider,
        selected_category=category,
        selected_difficulty=difficulty,
        query=q,
    )


# ---------------------------------------------------------------------------
# Static HTML Page Serving (Mirrors Vercel CDN public/ routing for local dev & tests)
# ---------------------------------------------------------------------------

STATIC_PAGE_MAP = {
    "/": "index.html",
    "/roadmap": "roadmap.html",
    "/sdlc": "sdlc.html",
    "/azure": "azure.html",
    "/aws": "aws.html",
    "/gcp": "gcp.html",
    "/ai-tools": "ai-tools.html",
    "/future": "future.html",
    "/projects": "projects.html",
    "/interview": "interview.html",
    "/certifications": "certifications.html",
    "/comparison": "comparison.html",
    "/videos": "videos.html",
    "/quiz": "quiz.html",
    "/glossary": "glossary.html",
    "/reports": "reports.html",
}


@web_bp.route("/")
@web_bp.route("/roadmap")
@web_bp.route("/sdlc")
@web_bp.route("/azure")
@web_bp.route("/aws")
@web_bp.route("/gcp")
@web_bp.route("/ai-tools")
@web_bp.route("/future")
@web_bp.route("/projects")
@web_bp.route("/interview")
@web_bp.route("/certifications")
@web_bp.route("/comparison")
@web_bp.route("/quiz")
@web_bp.route("/glossary")
@web_bp.route("/reports")
def serve_static_html_page():
    filename = STATIC_PAGE_MAP.get(request.path)
    if not filename or not (PUBLIC_DIR / filename).exists():
        abort(404)
    return send_from_directory(PUBLIC_DIR, filename)


@web_bp.route("/service/<service_id>")
def service_detail(service_id: str):
    try:
        item = services.get_service_by_id(service_id)
    except ValidationError:
        abort(404)
    if item is None:
        abort(404)
    return send_from_directory(PUBLIC_DIR, "service.html")


@web_bp.route("/topics/<slug>")
def topic_detail(slug: str):
    topic = services.get_topic_by_slug(slug)
    if topic is None:
        abort(404)
    return send_from_directory(PUBLIC_DIR, "topic.html")


# ---------------------------------------------------------------------------
# Stateless REST API Endpoints (Section 18)
# ---------------------------------------------------------------------------


@api_bp.route("/health", methods=["GET"])
def api_health():
    summary = services.get_coverage_summary()
    return jsonify(
        {
            "status": "healthy",
            "service": "AI Cloud Architecture & Automation Academy",
            "architecture": "Static HTML/CSS/JS (public/) + Python Flask (/videos & /api/*)",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "serverless_compatible": True,
            "counts": summary["counts"],
        }
    )


@api_bp.route("/services", methods=["GET"])
def api_services():
    provider = request.args.get("provider", "all")
    category = request.args.get("category", "all")
    difficulty = request.args.get("difficulty", "all")
    status = request.args.get("status", "all")
    q = request.args.get("q", "")
    page = _parse_int("page", 1)
    per_page = _parse_int("per_page", 24)

    if provider and provider.strip().lower() != "all":
        pool = services.get_services_by_provider(provider)
    else:
        pool = services.get_all_services()

    filtered = services.filter_services(
        pool,
        category=category,
        difficulty=difficulty,
        status=status,
        q=q,
    )
    return jsonify(services.paginate(filtered, page=page, per_page=per_page))


@api_bp.route("/services/<provider>", methods=["GET"])
def api_services_by_provider(provider: str):
    category = request.args.get("category", "all")
    difficulty = request.args.get("difficulty", "all")
    status = request.args.get("status", "all")
    q = request.args.get("q", "")
    page = _parse_int("page", 1)
    per_page = _parse_int("per_page", 24)

    pool = services.get_services_by_provider(provider)
    filtered = services.filter_services(
        pool,
        category=category,
        difficulty=difficulty,
        status=status,
        q=q,
    )
    result = services.paginate(filtered, page=page, per_page=per_page)
    result["provider"] = provider.strip().lower()
    return jsonify(result)


@api_bp.route("/service/<service_id>", methods=["GET"])
def api_service_detail(service_id: str):
    item = services.get_service_by_id(service_id)
    if item is None:
        return jsonify({"error": "Not Found", "message": f"Service '{service_id}' not found."}), 404
    return jsonify(item)


@api_bp.route("/videos", methods=["GET"])
def api_videos():
    provider = request.args.get("provider", "all")
    category = request.args.get("category", "all")
    difficulty = request.args.get("difficulty", "all")
    available_only = request.args.get("available_only", "false").lower() == "true"
    q = request.args.get("q", "")
    page = _parse_int("page", 1)
    per_page = _parse_int("per_page", 24)

    filtered = services.get_videos(
        provider=provider,
        category=category,
        difficulty=difficulty,
        available_only=available_only,
        q=q,
    )
    return jsonify(services.paginate(filtered, page=page, per_page=per_page))


@api_bp.route("/projects", methods=["GET"])
def api_projects():
    provider = request.args.get("provider", "all")
    difficulty = request.args.get("difficulty", "all")
    q = request.args.get("q", "")
    page = _parse_int("page", 1)
    per_page = _parse_int("per_page", 20)

    filtered = services.get_projects(provider=provider, difficulty=difficulty, q=q)
    return jsonify(services.paginate(filtered, page=page, per_page=per_page))


@api_bp.route("/search", methods=["GET"])
def api_search():
    q = request.args.get("q", "")
    provider = request.args.get("provider", "all")
    difficulty = request.args.get("difficulty", "all")
    limit = _parse_int("limit", 30)
    return jsonify(
        services.search_all(q, provider=provider, difficulty=difficulty, limit=limit)
    )


@api_bp.route("/roadmap", methods=["GET"])
def api_roadmap():
    return jsonify(services.get_roadmap())


@api_bp.route("/compare", methods=["GET"])
def api_compare():
    category = request.args.get("category", "all")
    q = request.args.get("q", "")
    rows = services.get_comparison(category=category, q=q)
    return jsonify({"total": len(rows), "items": rows})


@api_bp.route("/quiz", methods=["GET"])
def api_quiz():
    module = request.args.get("module", "all")
    difficulty = request.args.get("difficulty", "all")
    quizzes = services.get_quizzes(module=module, difficulty=difficulty)
    return jsonify({"total": len(quizzes), "items": quizzes})


@api_bp.route("/quiz/submit", methods=["POST"])
def api_quiz_submit():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        raise ValidationError("JSON request body is required.")
    quiz_id = payload.get("quiz_id", "")
    answers = payload.get("answers", {})
    if not isinstance(quiz_id, str) or not quiz_id.strip():
        raise ValidationError("Field 'quiz_id' is required.")
    return jsonify(services.grade_quiz(quiz_id.strip(), answers))
