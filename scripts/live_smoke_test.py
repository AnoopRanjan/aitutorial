"""Live HTTP integration smoke test against a running server instance."""

from __future__ import annotations

import json
import os
import urllib.request

BASE_URL = os.environ.get("ACADEMY_BASE_URL", "http://127.0.0.1:5000")

ROUTES = [
    "/",
    "/roadmap",
    "/sdlc",
    "/azure",
    "/aws",
    "/gcp",
    "/ai-tools",
    "/topics/ai-frontend-development",
    "/topics/agentic-ai",
    "/topics/ai-cybersecurity",
    "/future",
    "/projects",
    "/interview",
    "/certifications",
    "/videos",
    "/comparison",
    "/quiz",
    "/glossary",
    "/reports",
    "/service/aws-amazon-bedrock",
    "/service/azure-microsoft-foundry-azure-ai-foundry",
    "/service/gcp-vertex-ai",
]


def main() -> None:
    videos_embed_count = 0
    for route in ROUTES:
        with urllib.request.urlopen(BASE_URL + route, timeout=8) as resp:
            body = resp.read().decode("utf-8")
            assert resp.status == 200, f"Expected 200 on {route}, got {resp.status}"
            assert 'data-theme="light"' in body, f"Missing light theme on {route}"
            if route == "/videos":
                assert 'data-page="videos"' in body or "youtube-nocookie.com/embed/" in body

    with urllib.request.urlopen(BASE_URL + "/data/videos.json", timeout=8) as resp:
        vdata = json.loads(resp.read().decode("utf-8"))
        videos_embed_count = len(vdata)
        assert videos_embed_count == 33, f"Expected 33 videos in /data/videos.json, got {videos_embed_count}"

    with urllib.request.urlopen(BASE_URL + "/api/search?q=Bedrock", timeout=8) as resp:
        search_data = json.loads(resp.read().decode("utf-8"))
        assert search_data["total"] >= 1

    quiz_req = urllib.request.Request(
        BASE_URL + "/api/quiz/submit",
        data=json.dumps(
            {
                "quiz_id": "quiz-multi-cloud-foundations",
                "answers": {"q1": 0, "q2": 1, "q3": 2},
            }
        ).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(quiz_req, timeout=8) as resp:
        quiz_data = json.loads(resp.read().decode("utf-8"))
        assert quiz_data["passed"] is True
        assert quiz_data["score_percent"] == 100.0

    print(f"LIVE SMOKE TEST PASSED: {len(ROUTES)} routes, {videos_embed_count} video embeds, /api/search, and /api/quiz/submit")


if __name__ == "__main__":
    main()
