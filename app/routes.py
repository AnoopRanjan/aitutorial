"""Web page routes and stateless REST API endpoints."""

from __future__ import annotations

from datetime import datetime, timezone

from flask import Blueprint, abort, jsonify, render_template, request

from . import services
from .services import ValidationError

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
# Web Page Routes (All 25 Navigation Pages + SDLC, Service Detail, Quiz, Reports)
# ---------------------------------------------------------------------------


@web_bp.route("/")
def home():
    summary = services.get_coverage_summary()
    roadmap = services.get_roadmap()
    featured_projects = services.get_projects()[:6]
    featured_videos = [v for v in services.get_videos() if v.get("video_available")][:3]
    sdlc_preview = services.get_sdlc_stages()[:6]
    return render_template(
        "index.html",
        summary=summary,
        roadmap=roadmap,
        featured_projects=featured_projects,
        featured_videos=featured_videos,
        sdlc_preview=sdlc_preview,
    )


@web_bp.route("/roadmap")
def roadmap():
    roadmap_data = services.get_roadmap()
    return render_template("roadmap.html", roadmap=roadmap_data)


@web_bp.route("/sdlc")
def sdlc():
    stages = services.get_sdlc_stages()
    return render_template("sdlc.html", stages=stages)


def _render_catalogue(provider_key: str, title: str, subtitle: str, accent: str):
    items = services.get_services_by_provider(provider_key)
    categories = services.get_categories_for(items)
    selected_cat = request.args.get("category", "all")
    selected_diff = request.args.get("difficulty", "all")
    selected_status = request.args.get("status", "all")
    query = request.args.get("q", "")

    try:
        filtered = services.filter_services(
            items,
            category=selected_cat,
            difficulty=selected_diff,
            status=selected_status,
            q=query,
        )
    except ValidationError:
        filtered = items

    return render_template(
        "catalogue.html",
        provider_key=provider_key,
        page_title=title,
        page_subtitle=subtitle,
        accent=accent,
        services=filtered,
        total_unfiltered=len(items),
        categories=categories,
        selected_cat=selected_cat,
        selected_diff=selected_diff,
        selected_status=selected_status,
        query=query,
    )


@web_bp.route("/azure")
def azure():
    return _render_catalogue(
        "azure",
        "Microsoft Azure AI & Cloud Automation",
        "Verified Azure AI Foundry, Agent Service, Application, Data, and DevSecOps catalogue with retirement & Fabric guidance.",
        "azure",
    )


@web_bp.route("/aws")
def aws():
    return _render_catalogue(
        "aws",
        "Amazon AWS AI & Cloud Automation",
        "Amazon Bedrock, AgentCore, Amazon Nova, Strands Agents SDK, Kiro, Serverless, Data, and DevOps services.",
        "aws",
    )


@web_bp.route("/gcp")
def gcp():
    return _render_catalogue(
        "gcp",
        "Google Cloud AI & Agentic Platform",
        "Vertex AI, Gemini, Agent Development Kit (ADK), Agent Engine, Google Antigravity, Firebase Studio, Cloud Run, and BigQuery.",
        "gcp",
    )


@web_bp.route("/ai-tools")
def ai_tools():
    return _render_catalogue(
        "ai_tools",
        "Independent AI Tools & Frameworks",
        "AI Coding Agents, Frontend Builders, Foundation Models, Agentic Frameworks, Vector DBs, Workflow Automation, Security, and AIOps.",
        "ai_tools",
    )


@web_bp.route("/service/<service_id>")
def service_detail(service_id: str):
    try:
        item = services.get_service_by_id(service_id)
    except ValidationError:
        abort(404)
    if item is None:
        abort(404)

    related_videos = [
        v
        for v in services.get_videos()
        if item.get("video_id") and v.get("id") == item.get("video_id")
    ]
    return render_template(
        "service.html",
        service=item,
        related_video=related_videos[0] if related_videos else None,
    )


@web_bp.route("/topics/<slug>")
def topic_detail(slug: str):
    topic = services.get_topic_by_slug(slug)
    if topic is None:
        abort(404)
    all_topics = services.get_topics()
    return render_template("topic.html", topic=topic, all_topics=all_topics)


@web_bp.route("/future")
def future():
    items = services.get_future_technologies()
    selected_maturity = request.args.get("maturity", "all")
    if selected_maturity != "all":
        items = [i for i in items if i.get("maturity_code", "").lower() == selected_maturity.lower()]
    return render_template(
        "future.html",
        technologies=items,
        selected_maturity=selected_maturity,
    )


@web_bp.route("/projects")
def projects():
    provider = request.args.get("provider", "all")
    difficulty = request.args.get("difficulty", "all")
    q = request.args.get("q", "")
    try:
        items = services.get_projects(provider=provider, difficulty=difficulty, q=q)
    except ValidationError:
        items = services.get_projects()
    return render_template(
        "projects.html",
        projects=items,
        selected_provider=provider,
        selected_difficulty=difficulty,
        query=q,
    )


@web_bp.route("/interview")
def interview():
    provider = request.args.get("provider", "all")
    difficulty = request.args.get("difficulty", "all")
    q = request.args.get("q", "")
    try:
        items = services.get_interview_questions(provider=provider, difficulty=difficulty, q=q)
    except ValidationError:
        items = services.get_interview_questions()
    return render_template(
        "interview.html",
        questions=items,
        selected_provider=provider,
        selected_difficulty=difficulty,
        query=q,
    )


@web_bp.route("/certifications")
def certifications():
    provider = request.args.get("provider", "all")
    certs = services.get_certifications(provider=provider)
    return render_template(
        "certifications.html",
        certifications=certs,
        selected_provider=provider,
    )


@web_bp.route("/videos")
def videos():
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


@web_bp.route("/comparison")
def comparison():
    category = request.args.get("category", "all")
    q = request.args.get("q", "")
    all_rows = services.get_comparison()
    categories = [r.get("category", "") for r in all_rows]
    rows = services.get_comparison(category=category, q=q)
    return render_template(
        "comparison.html",
        rows=rows,
        categories=categories,
        selected_category=category,
        query=q,
    )


@web_bp.route("/quiz")
def quiz():
    quizzes = services.get_quizzes()
    return render_template("quiz.html", quizzes=quizzes)


@web_bp.route("/glossary")
def glossary():
    q = request.args.get("q", "")
    category = request.args.get("category", "all")
    all_terms = services.get_glossary()
    categories = sorted({t.get("category", "") for t in all_terms if t.get("category")})
    terms = services.get_glossary(q=q, category=category)
    return render_template(
        "glossary.html",
        terms=terms,
        categories=categories,
        selected_category=category,
        query=q,
    )


@web_bp.route("/reports")
def reports():
    summary = services.get_coverage_summary()
    return render_template("reports.html", summary=summary)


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
