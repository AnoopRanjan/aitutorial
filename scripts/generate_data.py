"""Compile all structured study modules into data/*.json files."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from scripts.data_builders.build_ai_tools import build_ai_tools  # noqa: E402
from scripts.data_builders.build_aws import build_aws_services  # noqa: E402
from scripts.data_builders.build_azure import build_azure_services  # noqa: E402
from scripts.data_builders.build_curriculum import (  # noqa: E402
    build_certifications,
    build_comparison,
    build_future_technologies,
    build_glossary,
    build_projects,
    build_quizzes,
    build_roadmap,
    build_videos,
    build_interview_questions,
)
from scripts.data_builders.build_gcp import build_gcp_services  # noqa: E402
from scripts.data_builders.build_sdlc_and_topics import (  # noqa: E402
    build_sdlc_stages,
    build_topics,
)


def write_json(filename: str, payload: object) -> None:
    out_dir = ROOT_DIR / "public" / "data"
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / filename
    with target.open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, separators=(",", ":"), ensure_ascii=False)
    if filename == "videos.json":
        api_target = ROOT_DIR / "api" / "videos.json"
        api_target.parent.mkdir(parents=True, exist_ok=True)
        with api_target.open("w", encoding="utf-8") as handle:
            json.dump(payload, handle, separators=(",", ":"), ensure_ascii=False)


def main() -> None:
    outputs = {
        "azure.json": build_azure_services(),
        "aws.json": build_aws_services(),
        "gcp.json": build_gcp_services(),
        "ai_tools.json": build_ai_tools(),
        "sdlc.json": build_sdlc_stages(),
        "topics.json": build_topics(),
        "videos.json": build_videos(),
        "comparison.json": build_comparison(),
        "projects.json": build_projects(),
        "future.json": build_future_technologies(),
        "roadmap.json": build_roadmap(),
        "certifications.json": build_certifications(),
        "interview.json": build_interview_questions(),
        "glossary.json": build_glossary(),
        "quizzes.json": build_quizzes(),
    }
    for fname, data in outputs.items():
        write_json(fname, data)
        count = len(data) if isinstance(data, list) else len(data.get("tracks", []))
        print(f"Wrote data/{fname} ({count} entries)")


if __name__ == "__main__":
    main()
