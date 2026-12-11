"""Integration and route tests for Flask web pages, REST APIs, validation, and security headers."""

from __future__ import annotations

import pytest

from app import NAV_GROUPS, create_app
from app.services import clear_caches


@pytest.fixture()
def client():
    clear_caches()
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


def test_all_navigation_pages_return_200_and_light_theme(client):
    paths = [item["path"] for group in NAV_GROUPS for item in group["items"]]
    assert len(paths) >= 25
    for path in paths:
        resp = client.get(path)
        assert resp.status_code == 200, f"Expected 200 for {path}, got {resp.status_code}"
        html = resp.get_data(as_text=True)
        assert 'data-theme="light"' in html


def test_service_detail_and_404_pages(client):
    resp = client.get("/service/azure-microsoft-foundry-azure-ai-foundry")
    assert resp.status_code == 200
    assert 'data-page="service"' in resp.get_data(as_text=True)

    api_detail = client.get("/api/service/azure-microsoft-foundry-azure-ai-foundry")
    assert api_detail.status_code == 200
    assert "Microsoft Foundry" in api_detail.get_json()["name"]

    not_found = client.get("/service/nonexistent-service-id")
    assert not_found.status_code == 404
    assert "Page Not Found" in not_found.get_data(as_text=True)


def test_security_headers_and_csp_on_responses(client):
    resp = client.get("/")
    assert resp.headers.get("X-Content-Type-Options") == "nosniff"
    assert resp.headers.get("X-Frame-Options") == "SAMEORIGIN"
    csp = resp.headers.get("Content-Security-Policy", "")
    assert "https://www.youtube-nocookie.com" in csp


def test_api_health_and_services_endpoints(client):
    health = client.get("/api/health")
    assert health.status_code == 200
    payload = health.get_json()
    assert payload["status"] == "healthy"
    assert payload["serverless_compatible"] is True
    assert payload["counts"]["total_services"] >= 300

    azure = client.get("/api/services/azure?per_page=10&page=1")
    assert azure.status_code == 200
    az_data = azure.get_json()
    assert az_data["provider"] == "azure"
    assert len(az_data["items"]) == 10
    assert az_data["pagination"]["total"] == 67

    bad_provider = client.get("/api/services/unknown-cloud")
    assert bad_provider.status_code == 400

    bad_page = client.get("/api/services?page=0")
    assert bad_page.status_code == 400


def test_api_search_roadmap_compare_videos_projects_and_quiz(client):
    search_resp = client.get("/api/search?q=Bedrock")
    assert search_resp.status_code == 200
    assert search_resp.get_json()["total"] >= 1

    empty_search = client.get("/api/search?q=")
    assert empty_search.status_code == 400

    roadmap = client.get("/api/roadmap")
    assert roadmap.status_code == 200
    assert roadmap.get_json()["total_hours"] == 100

    compare = client.get("/api/compare")
    assert compare.status_code == 200
    assert compare.get_json()["total"] == 21

    videos = client.get("/api/videos?available_only=true")
    assert videos.status_code == 200
    assert len(videos.get_json()["items"]) >= 12

    projects = client.get("/api/projects")
    assert projects.status_code == 200
    assert projects.get_json()["pagination"]["total"] == 18

    quiz_submit = client.post(
        "/api/quiz/submit",
        json={"quiz_id": "quiz-multi-cloud-foundations", "answers": {"q1": 0, "q2": 1, "q3": 2}},
    )
    assert quiz_submit.status_code == 200
    graded = quiz_submit.get_json()
    assert graded["score_percent"] == 100.0
    assert graded["passed"] is True


def test_vercel_mode_api_index_videos_and_health(monkeypatch):
    monkeypatch.setenv("VERCEL", "1")
    from api.index import create_app as create_vercel_app

    v_app = create_vercel_app()
    with v_app.test_client() as vc:
        assert vc.get("/api/health").status_code == 200
        v_resp = vc.get("/videos")
        assert v_resp.status_code == 200
        assert v_resp.get_data(as_text=True).count("youtube-nocookie.com/embed/") == 33
        assert vc.get("/api/videos").status_code == 200
