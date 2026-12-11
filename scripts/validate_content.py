"""Validate all JSON study material schemas, completeness, uniqueness, and video IDs."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "public" / "data"

REQUIRED_SERVICE_FIELDS = {
    "id",
    "name",
    "provider",
    "provider_label",
    "category",
    "difficulty",
    "status_code",
    "availability_status",
    "beginner_definition",
    "advanced_explanation",
    "why_required",
    "how_it_works",
    "key_features",
    "enterprise_use_cases",
    "advantages",
    "limitations",
    "security_considerations",
    "pricing_model",
    "prerequisites",
    "implementation_steps",
    "python_example",
    "csharp_example",
    "architecture_diagram",
    "equivalents",
    "official_docs_url",
    "official_training_video_url",
    "interview_questions",
    "practical_assignment",
    "future_relevance",
    "last_verified_date",
}


def load_json(name: str):
    path = DATA_DIR / name
    if not path.exists():
        raise FileNotFoundError(f"Missing required data file: {path}")
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def validate_all() -> list[str]:
    errors: list[str] = []
    seen_ids: set[str] = set()

    for fname in ("azure.json", "aws.json", "gcp.json", "ai_tools.json"):
        items = load_json(fname)
        if not isinstance(items, list) or not items:
            errors.append(f"{fname} must be a non-empty list.")
            continue
        for idx, item in enumerate(items):
            missing = REQUIRED_SERVICE_FIELDS - set(item.keys())
            if missing:
                errors.append(f"{fname}[{idx}] missing fields: {sorted(missing)}")
            sid = item.get("id", "")
            if sid in seen_ids:
                errors.append(f"Duplicate service id '{sid}' in {fname}")
            seen_ids.add(sid)
            if not str(item.get("beginner_definition", "")).strip():
                errors.append(f"{fname}[{idx}] ({sid}) has empty beginner_definition")
            if not str(item.get("official_docs_url", "")).startswith("https://"):
                errors.append(f"{fname}[{idx}] ({sid}) invalid official_docs_url")

    videos = load_json("videos.json")
    for idx, vid in enumerate(videos):
        avail = vid.get("video_available")
        yt_id = vid.get("youtube_id")
        if avail:
            if not isinstance(yt_id, str) or not re.fullmatch(r"[A-Za-z0-9_-]{11}", yt_id):
                errors.append(f"videos.json[{idx}] marked available but has invalid youtube_id: {yt_id!r}")
        else:
            if yt_id is not None:
                errors.append(f"videos.json[{idx}] marked unavailable should have youtube_id=null")
        if not str(vid.get("official_url", "")).startswith("https://"):
            errors.append(f"videos.json[{idx}] must have https official_url")

    sdlc = load_json("sdlc.json")
    if len(sdlc) != 20:
        errors.append(f"sdlc.json expected 20 stages, found {len(sdlc)}")

    projects = load_json("projects.json")
    if len(projects) != 18:
        errors.append(f"projects.json expected 18 projects, found {len(projects)}")

    future = load_json("future.json")
    if len(future) != 29:
        errors.append(f"future.json expected 29 technologies, found {len(future)}")

    comparison = load_json("comparison.json")
    if len(comparison) != 21:
        errors.append(f"comparison.json expected 21 categories, found {len(comparison)}")

    roadmap = load_json("roadmap.json")
    total_hours = sum(t.get("hours", 0) for t in roadmap.get("tracks", []))
    if total_hours != 100:
        errors.append(f"roadmap.json expected 100 total hours, found {total_hours}")

    return errors


def main() -> int:
    errors = validate_all()
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print("All JSON study content checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
