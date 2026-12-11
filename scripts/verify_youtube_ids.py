"""Verify YouTube video IDs via YouTube oEmbed and embed HTML inspection."""

from __future__ import annotations

import json
import urllib.request
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent


def check_video(yid: str) -> dict:
    oembed = f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={yid}&format=json"
    req = urllib.request.Request(oembed, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            meta = json.loads(resp.read().decode("utf-8"))
        embed_url = f"https://www.youtube-nocookie.com/embed/{yid}"
        ereq = urllib.request.Request(embed_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(ereq, timeout=10) as eresp:
            html = eresp.read().decode("utf-8", errors="ignore")
        blocked = (
            '"status":"ERROR"' in html
            or '"status":"UNPLAYABLE"' in html
            or "Video unavailable" in html
            or "Playback on other websites has been disabled" in html
        )
        return {
            "ok": not blocked,
            "oembed_ok": True,
            "blocked": blocked,
            "title": meta.get("title"),
            "author": meta.get("author_name"),
        }
    except Exception as exc:
        return {"ok": False, "oembed_ok": False, "blocked": True, "error": str(exc)}


def main() -> None:
    videos = json.loads((ROOT_DIR / "public" / "data" / "videos.json").read_text(encoding="utf-8"))
    for v in videos:
        yid = v.get("youtube_id")
        if not yid:
            print(f"{v['id']}: NO_ID (fallback)")
            continue
        res = check_video(yid)
        print(f"{v['id']} ({yid}): {res}")


if __name__ == "__main__":
    main()
