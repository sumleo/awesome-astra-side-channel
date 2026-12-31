#!/usr/bin/env python3
"""Look up the original video behind each case and write data/media.json.

    python3 scripts/fetch_media.py            # everything
    python3 scripts/fetch_media.py --only x   # one platform: x, youtube, bilibili

Nothing is downloaded or re-hosted. For every case whose source is a
YouTube, Bilibili or X post with a video, this records the platform, the
video's ID, and the address of the cover image on the platform's own
servers. The website uses that to play the original in the platform's
player; the READMEs use the cover as a link to the original.

X and YouTube need only the standard library. Bilibili turns away plain
HTTP clients, so its covers are read through a headless browser:

    pip install playwright && playwright install chromium

Without it, Bilibili entries keep whatever cover the file already had.
"""
from __future__ import annotations

import argparse
import asyncio
import json
import re
import sys
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "cases.json"
OUT = ROOT / "data" / "media.json"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"

# Clips of people who did not agree to be tested on. The list links to
# them, because the dispute is the point, but never shows or embeds them.
NO_EMBED = {
    "skalski-meghan-markle",
    "pacers-couple",
    "kriskay-lebron",
    "hqmank-amodei-60-minutes",
    "alexmichael-shedeur-sanders",
    "chetaslua-kylie-jenner",
    "realsert-xi-wang-yi",
    "break-the-build-effort",
    "noclipepe-webcam-location",
    "aimikoda-lie-detector",
    "sobradob-holmes-lie",
    "leafyeah-justin-sun",
    "informative-media-lip",
    "thijs-jshred",
}

PATTERNS = {
    "youtube": re.compile(r"(?:youtube\.com/watch\?v=|youtu\.be/)([\w-]{11})"),
    "bilibili": re.compile(r"bilibili\.com/video/(BV\w+)"),
    "x": re.compile(r"(?:x|twitter)\.com/\w+/status/(\d+)"),
}


def identify(url: str):
    for platform, pattern in PATTERNS.items():
        m = pattern.search(url)
        if m:
            return platform, m.group(1)
    return None


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as res:
        return res.read()


def youtube(video_id: str) -> dict | None:
    for name in ("maxresdefault", "hq720", "mqdefault"):
        poster = f"https://i.ytimg.com/vi/{video_id}/{name}.jpg"
        try:
            get(poster)
            return {"poster": poster, "width": 16, "height": 9}
        except OSError:
            continue
    return None


def x(tweet_id: str) -> dict | None:
    """A post counts only if it carries a video."""
    post = json.loads(get(f"https://cdn.syndication.twimg.com/tweet-result?id={tweet_id}&token=a"))
    video = post.get("video") or {}
    if not video.get("poster"):
        return None
    ratio = video.get("aspectRatio") or [16, 9]
    out = {"poster": video["poster"], "width": ratio[0], "height": ratio[1]}
    if video.get("durationMs"):
        out["seconds"] = round(video["durationMs"] / 1000)
    return out


async def bilibili(ids: list[str]) -> dict[str, dict]:
    try:
        from playwright.async_api import async_playwright
    except ImportError:
        print("playwright is not installed: keeping the Bilibili covers already on file.", file=sys.stderr)
        return {}
    read = """() => {
      const v = window.__INITIAL_STATE__ && window.__INITIAL_STATE__.videoData;
      return v && v.pic ? {pic: v.pic, seconds: v.duration, w: v.dimension && v.dimension.width, h: v.dimension && v.dimension.height} : null;
    }"""
    found = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(user_agent=UA, locale="zh-CN")
        for bvid in ids:
            for _ in range(3):
                page = await context.new_page()
                try:
                    await page.goto(f"https://www.bilibili.com/video/{bvid}/", wait_until="domcontentloaded", timeout=30000)
                    await page.wait_for_function("() => window.__INITIAL_STATE__ && window.__INITIAL_STATE__.videoData", timeout=8000)
                    info = await page.evaluate(read)
                    if info:
                        poster = re.sub(r"^http:", "https:", info["pic"]) + "@640w_360h_1c.jpg"
                        found[bvid] = {"poster": poster, "width": info.get("w") or 16, "height": info.get("h") or 9, "seconds": info.get("seconds")}
                        break
                except Exception:
                    await page.wait_for_timeout(1500)
                finally:
                    await page.close()
            print(f"  bilibili {bvid}: {'ok' if bvid in found else 'no cover'}")
        await browser.close()
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description="Look up the original video behind each case.")
    parser.add_argument("--only", choices=sorted(PATTERNS), help="refresh one platform and keep the rest")
    args = parser.parse_args()

    cases = json.loads(DATA.read_text(encoding="utf-8"))["cases"]
    old = json.loads(OUT.read_text(encoding="utf-8")).get("videos", {}) if OUT.exists() else {}
    videos, wanted = {}, []
    for case in cases:
        hit = identify(case["source_url"])
        if hit and case["id"] not in NO_EMBED:
            wanted.append((case["id"], *hit))

    def refresh(platform):
        return args.only in (None, platform)

    covers = asyncio.run(bilibili([vid for _, platform, vid in wanted if platform == "bilibili"])) if refresh("bilibili") else {}

    for case_id, platform, vid in wanted:
        entry = {"platform": platform, "id": vid}
        before = old.get(case_id, {})
        if not refresh(platform):
            info = {k: v for k, v in before.items() if k not in entry} if before.get("id") == vid else None
            if platform == "x" and info is None:
                continue
        elif platform == "bilibili":
            info = covers.get(vid) or ({k: v for k, v in before.items() if k not in entry} if before.get("id") == vid else {})
        else:
            try:
                info = youtube(vid) if platform == "youtube" else x(vid)
            except (OSError, ValueError) as err:
                print(f"  {platform} {vid}: {err}", file=sys.stderr)
                info = {k: v for k, v in before.items() if k not in entry} or None
            if info is None:
                # An X post with no video is just a link; a YouTube video always plays.
                if platform == "x":
                    print(f"  x {vid}: no video in the post, skipped")
                    continue
                info = {}
            else:
                print(f"  {platform} {vid}: ok")
        entry.update({k: v for k, v in (info or {}).items() if v})
        videos[case_id] = entry

    doc = {
        "updated": date.today().isoformat(),
        "about": "Where each case's original video lives. Written by scripts/fetch_media.py; nothing here is a copy of the video.",
        "videos": videos,
    }
    OUT.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    by = {}
    for v in videos.values():
        by[v["platform"]] = by.get(v["platform"], 0) + 1
    print(f"data/media.json: {len(videos)} of {len(cases)} cases have an original video ({by}); {sum(1 for v in videos.values() if v.get('poster'))} with a cover.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
