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
    for route in ROUTES:
        with urllib.request.urlopen(BASE_URL + route, timeout=8) as resp:
            body = resp.read().decode("utf-8")
            assert resp.status == 200, f"Expected 200 on {route}, got {resp.status}"
            assert 'data-theme="light"' in body, f"Missing light theme on {route}"
            if route == "/videos":
                assert "Video Unavailable for Embed" not in body
                embed_count = body.count("youtube-nocookie.com/embed/")
                assert embed_count == 20, f"Expected 20 embeds, got {embed_count}"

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

    print(f"LIVE SMOKE TEST PASSED: {len(ROUTES)} routes, 20 video embeds, /api/search, and /api/quiz/submit")


if __name__ == "__main__":
    main()
