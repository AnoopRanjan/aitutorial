"""Stateless JSON study-material loader and query helpers for Vercel serverless execution."""

from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "public" / "data"

PROVIDER_FILES = {
    "azure": "azure.json",
    "aws": "aws.json",
    "gcp": "gcp.json",
    "ai_tools": "ai_tools.json",
}

PROVIDER_LABELS = {
    "azure": "Microsoft Azure",
    "aws": "Amazon AWS",
    "gcp": "Google Cloud",
    "ai_tools": "Independent AI Tools",
}

VALID_DIFFICULTIES = {"beginner", "intermediate", "advanced"}
VALID_STATUSES = {"ga", "preview", "deprecated", "retired"}


class ValidationError(ValueError):
    """Raised when API query parameters or payloads fail server-side validation."""


@lru_cache(maxsize=32)
def _load_json(filename: str) -> Any:
    path = DATA_DIR / filename
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def clear_caches() -> None:
    """Clear in-memory JSON caches (useful during tests)."""
    _load_json.cache_clear()


def get_services_by_provider(provider: str) -> list[dict[str, Any]]:
    normalized = provider.strip().lower().replace("-", "_")
    if normalized not in PROVIDER_FILES:
        raise ValidationError(
            f"Invalid provider '{provider}'. Expected one of: azure, aws, gcp, ai_tools."
        )
    data = _load_json(PROVIDER_FILES[normalized])
    return list(data) if isinstance(data, list) else []


def get_all_services() -> list[dict[str, Any]]:
    combined: list[dict[str, Any]] = []
    for key in ("azure", "aws", "gcp", "ai_tools"):
        combined.extend(get_services_by_provider(key))
    return combined


def get_service_by_id(service_id: str) -> dict[str, Any] | None:
    clean_id = service_id.strip().lower()
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]{1,99}", clean_id):
        raise ValidationError("Invalid service identifier format.")
    for item in get_all_services():
        if item.get("id") == clean_id:
            return item
    return None


def filter_services(
    services: list[dict[str, Any]],
    *,
    category: str | None = None,
    difficulty: str | None = None,
    status: str | None = None,
    q: str | None = None,
) -> list[dict[str, Any]]:
    results = services

    if category and category.strip().lower() != "all":
        cat_clean = category.strip().lower()
        results = [
            s for s in results if s.get("category", "").strip().lower() == cat_clean
        ]

    if difficulty and difficulty.strip().lower() != "all":
        diff_clean = difficulty.strip().lower()
        if diff_clean not in VALID_DIFFICULTIES:
            raise ValidationError(
                "Invalid difficulty. Must be beginner, intermediate, or advanced."
            )
        results = [
            s for s in results if s.get("difficulty", "").strip().lower() == diff_clean
        ]

    if status and status.strip().lower() != "all":
        status_clean = status.strip().lower()
        if status_clean not in VALID_STATUSES:
            raise ValidationError(
                "Invalid status. Must be ga, preview, deprecated, or retired."
            )
        results = [
            s for s in results if s.get("status_code", "").strip().lower() == status_clean
        ]

    if q and q.strip():
        query = q.strip().lower()
        if len(query) > 120:
            raise ValidationError("Search query must be 120 characters or fewer.")
        results = [s for s in results if _matches_query(s, query)]

    return results


def _matches_query(item: dict[str, Any], query: str) -> bool:
    haystack_parts = [
        str(item.get("name", "")),
        str(item.get("provider_label", "")),
        str(item.get("category", "")),
        str(item.get("beginner_definition", "")),
        str(item.get("advanced_explanation", "")),
        " ".join(item.get("key_features", []) if isinstance(item.get("key_features"), list) else []),
        " ".join(item.get("enterprise_use_cases", []) if isinstance(item.get("enterprise_use_cases"), list) else []),
    ]
    return query in " ".join(haystack_parts).lower()


def paginate(items: list[Any], page: int = 1, per_page: int = 24) -> dict[str, Any]:
    if page < 1:
        raise ValidationError("Page number must be >= 1.")
    if per_page < 1 or per_page > 100:
        raise ValidationError("per_page must be between 1 and 100.")
    total = len(items)
    total_pages = max(1, (total + per_page - 1) // per_page)
    start = (page - 1) * per_page
    end = start + per_page
    return {
        "items": items[start:end],
        "pagination": {
            "page": page,
            "per_page": per_page,
            "total": total,
            "total_pages": total_pages,
            "has_next": page < total_pages,
            "has_prev": page > 1,
        },
    }


def get_categories_for(services: list[dict[str, Any]]) -> list[str]:
    seen: list[str] = []
    for svc in services:
        cat = svc.get("category", "")
        if cat and cat not in seen:
            seen.append(cat)
    return seen


def get_sdlc_stages() -> list[dict[str, Any]]:
    data = _load_json("sdlc.json")
    return list(data) if isinstance(data, list) else []


def get_topics() -> list[dict[str, Any]]:
    data = _load_json("topics.json")
    return list(data) if isinstance(data, list) else []


def get_topic_by_slug(slug: str) -> dict[str, Any] | None:
    clean_slug = slug.strip().lower()
    for topic in get_topics():
        if topic.get("slug") == clean_slug:
            return topic
    return None


def get_future_technologies() -> list[dict[str, Any]]:
    data = _load_json("future.json")
    return list(data) if isinstance(data, list) else []


def get_videos(
    *,
    provider: str | None = None,
    category: str | None = None,
    difficulty: str | None = None,
    available_only: bool = False,
    q: str | None = None,
) -> list[dict[str, Any]]:
    videos = list(_load_json("videos.json") or [])
    if provider and provider.strip().lower() != "all":
        p = provider.strip().lower()
        videos = [v for v in videos if v.get("provider", "").lower() == p]
    if category and category.strip().lower() != "all":
        c = category.strip().lower()
        videos = [v for v in videos if v.get("category", "").lower() == c]
    if difficulty and difficulty.strip().lower() != "all":
        d = difficulty.strip().lower()
        if d not in VALID_DIFFICULTIES:
            raise ValidationError("Invalid difficulty filter.")
        videos = [v for v in videos if v.get("difficulty", "").lower() == d]
    if available_only:
        videos = [v for v in videos if v.get("video_available") is True]
    if q and q.strip():
        query = q.strip().lower()
        videos = [
            v
            for v in videos
            if query in f"{v.get('title', '')} {v.get('channel', '')} {v.get('technology', '')}".lower()
        ]
    return videos


def get_projects(
    *,
    provider: str | None = None,
    difficulty: str | None = None,
    q: str | None = None,
) -> list[dict[str, Any]]:
    projects = list(_load_json("projects.json") or [])
    if provider and provider.strip().lower() != "all":
        p = provider.strip().lower()
        projects = [
            proj
            for proj in projects
            if p in [c.lower() for c in proj.get("clouds", [])]
        ]
    if difficulty and difficulty.strip().lower() != "all":
        d = difficulty.strip().lower()
        if d not in VALID_DIFFICULTIES:
            raise ValidationError("Invalid difficulty filter.")
        projects = [proj for proj in projects if proj.get("difficulty", "").lower() == d]
    if q and q.strip():
        query = q.strip().lower()
        projects = [
            proj
            for proj in projects
            if query
            in f"{proj.get('title', '')} {proj.get('summary', '')} {' '.join(proj.get('stack', []))}".lower()
        ]
    return projects


def get_roadmap() -> dict[str, Any]:
    data = _load_json("roadmap.json")
    return dict(data) if isinstance(data, dict) else {"total_hours": 100, "tracks": []}


def get_comparison(
    *,
    category: str | None = None,
    q: str | None = None,
) -> list[dict[str, Any]]:
    rows = list(_load_json("comparison.json") or [])
    if category and category.strip().lower() != "all":
        c = category.strip().lower()
        rows = [r for r in rows if r.get("category", "").lower() == c]
    if q and q.strip():
        query = q.strip().lower()
        rows = [
            r
            for r in rows
            if query
            in (
                f"{r.get('category', '')} {r.get('azure', '')} {r.get('aws', '')} "
                f"{r.get('gcp', '')} {r.get('independent', '')} {r.get('key_differences', '')}"
            ).lower()
        ]
    return rows


def get_certifications(provider: str | None = None) -> list[dict[str, Any]]:
    certs = list(_load_json("certifications.json") or [])
    if provider and provider.strip().lower() != "all":
        p = provider.strip().lower()
        certs = [c for c in certs if c.get("provider", "").lower() == p]
    return certs


def get_interview_questions(
    *,
    provider: str | None = None,
    difficulty: str | None = None,
    q: str | None = None,
) -> list[dict[str, Any]]:
    items = list(_load_json("interview.json") or [])
    if provider and provider.strip().lower() != "all":
        p = provider.strip().lower()
        items = [i for i in items if i.get("provider", "").lower() == p]
    if difficulty and difficulty.strip().lower() != "all":
        d = difficulty.strip().lower()
        if d not in VALID_DIFFICULTIES:
            raise ValidationError("Invalid difficulty filter.")
        items = [i for i in items if i.get("difficulty", "").lower() == d]
    if q and q.strip():
        query = q.strip().lower()
        items = [
            i
            for i in items
            if query in f"{i.get('question', '')} {i.get('answer', '')} {i.get('topic', '')}".lower()
        ]
    return items


def get_glossary(q: str | None = None, category: str | None = None) -> list[dict[str, Any]]:
    terms = list(_load_json("glossary.json") or [])
    if category and category.strip().lower() != "all":
        c = category.strip().lower()
        terms = [t for t in terms if t.get("category", "").lower() == c]
    if q and q.strip():
        query = q.strip().lower()
        terms = [
            t
            for t in terms
            if query in f"{t.get('term', '')} {t.get('definition', '')} {t.get('enterprise_note', '')}".lower()
        ]
    return terms


def get_quizzes(module: str | None = None, difficulty: str | None = None) -> list[dict[str, Any]]:
    quizzes = list(_load_json("quizzes.json") or [])
    if module and module.strip().lower() != "all":
        m = module.strip().lower()
        quizzes = [qz for qz in quizzes if qz.get("module_id", "").lower() == m]
    if difficulty and difficulty.strip().lower() != "all":
        d = difficulty.strip().lower()
        if d not in VALID_DIFFICULTIES:
            raise ValidationError("Invalid difficulty filter.")
        quizzes = [qz for qz in quizzes if qz.get("difficulty", "").lower() == d]
    return quizzes


def grade_quiz(quiz_id: str, answers: dict[str, int]) -> dict[str, Any]:
    quizzes = get_quizzes()
    target = next((q for q in quizzes if q.get("id") == quiz_id), None)
    if target is None:
        raise ValidationError(f"Quiz '{quiz_id}' not found.")

    questions = target.get("questions", [])
    if not isinstance(answers, dict):
        raise ValidationError("Answers payload must be an object mapping question id to choice index.")

    correct_count = 0
    breakdown: list[dict[str, Any]] = []
    for question in questions:
        qid = question["id"]
        selected = answers.get(qid)
        expected = question["correct_index"]
        is_correct = isinstance(selected, int) and selected == expected
        if is_correct:
            correct_count += 1
        breakdown.append(
            {
                "question_id": qid,
                "selected": selected,
                "correct_index": expected,
                "is_correct": is_correct,
                "explanation": question.get("explanation", ""),
            }
        )

    total = len(questions)
    score_pct = round((correct_count / total) * 100, 1) if total else 0.0
    return {
        "quiz_id": quiz_id,
        "title": target.get("title", ""),
        "correct": correct_count,
        "total": total,
        "score_percent": score_pct,
        "passed": score_pct >= 70.0,
        "breakdown": breakdown,
    }


def search_all(
    q: str,
    *,
    provider: str | None = None,
    difficulty: str | None = None,
    limit: int = 30,
) -> dict[str, Any]:
    query = q.strip().lower()
    if not query:
        raise ValidationError("Query parameter 'q' is required.")
    if len(query) > 120:
        raise ValidationError("Query parameter 'q' must be 120 characters or fewer.")
    if limit < 1 or limit > 100:
        raise ValidationError("Limit must be between 1 and 100.")

    matches: list[dict[str, Any]] = []

    services = get_all_services()
    if provider and provider.strip().lower() != "all":
        p_norm = provider.strip().lower().replace("-", "_")
        services = [s for s in services if s.get("provider") == p_norm]
    services = filter_services(services, difficulty=difficulty, q=query)
    for svc in services:
        matches.append(
            {
                "type": "service",
                "id": svc["id"],
                "title": svc["name"],
                "subtitle": f"{svc['provider_label']} • {svc['category']}",
                "difficulty": svc.get("difficulty", "intermediate"),
                "provider": svc.get("provider", ""),
                "url": f"/service/{svc['id']}",
                "snippet": svc.get("beginner_definition", ""),
            }
        )

    for stage in get_sdlc_stages():
        blob = f"{stage.get('title', '')} {stage.get('purpose', '')} {' '.join(stage.get('recommended_tools', []))}".lower()
        if query in blob:
            matches.append(
                {
                    "type": "sdlc",
                    "id": stage["id"],
                    "title": f"Stage {stage['stage_number']}: {stage['title']}",
                    "subtitle": "Complete Automated SDLC",
                    "difficulty": stage.get("difficulty", "intermediate"),
                    "provider": "ai_tools",
                    "url": f"/sdlc#{stage['id']}",
                    "snippet": stage.get("purpose", ""),
                }
            )

    for topic in get_topics():
        blob = f"{topic.get('title', '')} {topic.get('summary', '')} {topic.get('beginner_overview', '')}".lower()
        if query in blob:
            matches.append(
                {
                    "type": "topic",
                    "id": topic["slug"],
                    "title": topic["title"],
                    "subtitle": topic.get("section_group", "Learning Module"),
                    "difficulty": topic.get("difficulty", "intermediate"),
                    "provider": "ai_tools",
                    "url": f"/topics/{topic['slug']}",
                    "snippet": topic.get("summary", ""),
                }
            )

    for proj in get_projects(provider=provider, difficulty=difficulty, q=query):
        matches.append(
            {
                "type": "project",
                "id": proj["id"],
                "title": proj["title"],
                "subtitle": f"Real-World Project • {', '.join(proj.get('clouds', []))}",
                "difficulty": proj.get("difficulty", "intermediate"),
                "provider": (proj.get("clouds") or ["ai_tools"])[0].lower(),
                "url": f"/projects#{proj['id']}",
                "snippet": proj.get("summary", ""),
            }
        )

    for fut in get_future_technologies():
        blob = f"{fut.get('name', '')} {fut.get('summary', '')} {fut.get('maturity', '')}".lower()
        if query in blob:
            matches.append(
                {
                    "type": "future",
                    "id": fut["id"],
                    "title": fut["name"],
                    "subtitle": f"Future Tech • {fut.get('maturity', '')}",
                    "difficulty": "advanced",
                    "provider": "ai_tools",
                    "url": f"/future#{fut['id']}",
                    "snippet": fut.get("summary", ""),
                }
            )

    for term in get_glossary(q=query):
        matches.append(
            {
                "type": "glossary",
                "id": term["id"],
                "title": term["term"],
                "subtitle": f"Glossary • {term.get('category', '')}",
                "difficulty": "beginner",
                "provider": "ai_tools",
                "url": f"/glossary#{term['id']}",
                "snippet": term.get("definition", ""),
            }
        )

    return {
        "query": q.strip(),
        "total": len(matches),
        "results": matches[:limit],
    }


def get_coverage_summary() -> dict[str, Any]:
    azure = get_services_by_provider("azure")
    aws = get_services_by_provider("aws")
    gcp = get_services_by_provider("gcp")
    ai_tools = get_services_by_provider("ai_tools")
    all_services = azure + aws + gcp + ai_tools
    videos = get_videos()
    verified_videos = [v for v in videos if v.get("video_available")]
    unverified_videos = [v for v in videos if not v.get("video_available")]

    status_counts: dict[str, int] = {"ga": 0, "preview": 0, "deprecated": 0, "retired": 0}
    for svc in all_services:
        code = svc.get("status_code", "ga")
        status_counts[code] = status_counts.get(code, 0) + 1

    return {
        "counts": {
            "azure": len(azure),
            "aws": len(aws),
            "gcp": len(gcp),
            "ai_tools": len(ai_tools),
            "total_services": len(all_services),
            "sdlc_stages": len(get_sdlc_stages()),
            "topic_modules": len(get_topics()),
            "projects": len(get_projects()),
            "future_technologies": len(get_future_technologies()),
            "comparison_categories": len(get_comparison()),
            "roadmap_hours": get_roadmap().get("total_hours", 100),
            "videos_total": len(videos),
            "videos_verified_embeddable": len(verified_videos),
            "videos_fallback_docs_only": len(unverified_videos),
            "certifications": len(get_certifications()),
            "interview_questions": len(get_interview_questions()),
            "glossary_terms": len(get_glossary()),
            "quizzes": len(get_quizzes()),
        },
        "status_breakdown": status_counts,
        "unverified_videos": [
            {
                "id": v.get("id"),
                "title": v.get("title"),
                "channel": v.get("channel"),
                "official_url": v.get("official_url"),
            }
            for v in unverified_videos
        ],
    }
