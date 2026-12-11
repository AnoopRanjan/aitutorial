"""Content verification tests ensuring all required services, SDLC stages, and schemas are present."""

from __future__ import annotations

from scripts.validate_content import validate_all
from scripts.validate_links import validate_internal_routes_and_links
from app import services


def test_json_content_integrity_and_no_duplicates():
    errors = validate_all()
    assert errors == [], f"Content validation errors: {errors}"


def test_internal_routes_and_links_integrity():
    errors = validate_internal_routes_and_links()
    assert errors == [], f"Link validation errors: {errors}"


def test_verified_status_distinctions_present():
    roo = services.get_service_by_id("ai_tools-roo-code")
    assert roo is not None
    assert roo["status_code"] == "retired"

    redis = services.get_service_by_id("azure-azure-managed-redis")
    assert redis is not None
    assert redis["status_code"] == "ga"

    synapse = services.get_service_by_id("azure-azure-synapse-analytics")
    assert synapse is not None
    assert synapse["status_code"] == "deprecated"
