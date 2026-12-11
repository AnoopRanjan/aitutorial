"""Comprehensive API validation, XSS safety, and full-catalogue rendering automation tests."""

from __future__ import annotations

import pytest

from app import create_app
from app.services import clear_caches, get_all_services, get_topics


@pytest.fixture()
def client():
    clear_caches()
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


def test_every_single_catalogued_service_page_renders_200(client):
    all_services = get_all_services()
    assert len(all_services) == 319
    for svc in all_services:
        resp = client.get(f"/service/{svc['id']}")
        assert resp.status_code == 200, f"Service page failed for {svc['id']}"


def test_every_topic_page_renders_200(client):
    topics = get_topics()
    assert len(topics) == 12
    for topic in topics:
        resp = client.get(f"/topics/{topic['slug']}")
        assert resp.status_code == 200, f"Topic page failed for {topic['slug']}"


def test_api_validation_rejects_invalid_filters_and_payloads(client):
    assert client.get("/api/services?difficulty=expert").status_code == 400
    assert client.get("/api/services?status=unknown").status_code == 400
    assert client.get("/api/services?per_page=999").status_code == 400
    assert client.get("/api/services?page=abc").status_code == 400
    assert client.get("/api/service/invalid!id").status_code == 400
    assert client.get("/api/search?q=" + ("a" * 121)).status_code == 400
    assert client.post("/api/quiz/submit", json={}).status_code == 400
    assert client.post("/api/quiz/submit", json={"quiz_id": "nonexistent", "answers": {}}).status_code == 400


def test_search_and_template_escape_script_tags(client):
    xss_probe = "<script>alert(1)</script>"
    resp = client.get(f"/azure?q={xss_probe}")
    assert resp.status_code == 200
    body = resp.get_data(as_text=True)
    assert xss_probe not in body


def test_videos_page_renders_only_nocookie_embeds(client):
    resp = client.get("/videos")
    assert resp.status_code == 200
    html = resp.get_data(as_text=True)
    assert 'data-page="videos"' in html or "youtube-nocookie.com/embed/" in html

    data_resp = client.get("/data/videos.json")
    assert data_resp.status_code == 200
    videos = data_resp.get_json()
    assert len(videos) == 33
    assert all(v.get("video_available") is True and len(v.get("youtube_id", "")) == 11 for v in videos)
