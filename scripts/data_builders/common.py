"""Shared helpers for building verified, schema-complete service study cards."""

from __future__ import annotations

import re
from typing import Any

VERIFIED_DATE = "2026-12-11"


def slugify(value: str) -> str:
    clean = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return clean


def build_service_record(
    *,
    service_id: str,
    name: str,
    provider: str,
    provider_label: str,
    category: str,
    difficulty: str,
    status_code: str,
    availability_status: str,
    beginner_definition: str,
    advanced_explanation: str,
    why_required: str,
    how_it_works: str,
    key_features: list[str],
    enterprise_use_cases: list[str],
    advantages: list[str],
    limitations: list[str],
    security_considerations: str,
    pricing_model: str,
    prerequisites: list[str],
    implementation_steps: list[str],
    python_example: str,
    csharp_example: str,
    architecture_diagram: str,
    equivalents: dict[str, str],
    official_docs_url: str,
    official_training_video_url: str,
    video_id: str | None,
    interview_questions: list[dict[str, str]],
    practical_assignment: str,
    future_relevance: str,
) -> dict[str, Any]:
    return {
        "id": service_id,
        "name": name,
        "provider": provider,
        "provider_label": provider_label,
        "category": category,
        "difficulty": difficulty,
        "status_code": status_code,
        "availability_status": availability_status,
        "beginner_definition": beginner_definition,
        "advanced_explanation": advanced_explanation,
        "why_required": why_required,
        "how_it_works": how_it_works,
        "key_features": key_features,
        "enterprise_use_cases": enterprise_use_cases,
        "advantages": advantages,
        "limitations": limitations,
        "security_considerations": security_considerations,
        "pricing_model": pricing_model,
        "prerequisites": prerequisites,
        "implementation_steps": implementation_steps,
        "python_example": python_example,
        "csharp_example": csharp_example,
        "architecture_diagram": architecture_diagram,
        "equivalents": equivalents,
        "official_docs_url": official_docs_url,
        "official_training_video_url": official_training_video_url,
        "video_id": video_id,
        "interview_questions": interview_questions,
        "practical_assignment": practical_assignment,
        "future_relevance": future_relevance,
        "last_verified_date": VERIFIED_DATE,
    }
