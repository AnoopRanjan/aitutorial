"""Validate internal navigation paths, cross-references, and external URL formatting."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app import NAV_GROUPS, create_app  # noqa: E402


def validate_internal_routes_and_links() -> list[str]:
    errors: list[str] = []
    app = create_app()
    client = app.test_client()

    # Verify every sidebar navigation item returns HTTP 200
    for group in NAV_GROUPS:
        for item in group["items"]:
            path = item["path"]
            resp = client.get(path)
            if resp.status_code != 200:
                errors.append(f"Sidebar route {path} returned HTTP {resp.status_code}")

    # Verify every video_id reference in service JSONs exists in public/data/videos.json
    videos_path = ROOT_DIR / "public" / "data" / "videos.json"
    with videos_path.open("r", encoding="utf-8") as handle:
        video_ids = {v["id"] for v in json.load(handle)}

    for fname in ("azure.json", "aws.json", "gcp.json", "ai_tools.json"):
        with (ROOT_DIR / "public" / "data" / fname).open("r", encoding="utf-8") as handle:
            for item in json.load(handle):
                vid_ref = item.get("video_id")
                if vid_ref and vid_ref not in video_ids:
                    errors.append(f"{fname} item '{item['id']}' references missing video_id '{vid_ref}'")
                for url_field in ("official_docs_url", "official_training_video_url"):
                    parsed = urlparse(item.get(url_field, ""))
                    if parsed.scheme != "https" or not parsed.netloc:
                        errors.append(f"{fname} item '{item['id']}' has invalid {url_field}: {item.get(url_field)!r}")

    return errors


def main() -> int:
    errors = validate_internal_routes_and_links()
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print("All internal routes and link formatting checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
