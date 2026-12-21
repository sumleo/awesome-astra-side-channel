#!/usr/bin/env python3
"""Render the illustrated demos in demos/ into assets/demos/.

    python3 scripts/render_demos.py              # all scenes, all languages
    python3 scripts/render_demos.py --lang es    # only Spanish
    python3 scripts/render_demos.py hw px        # only these scenes

demos/ is a HyperFrames project (https://hyperframes.heygen.com): one
reel of 10-second scenes, each an illustration of one test. For every
scene listed under "demos" in data/cases.json this writes, per language:

    assets/demos/<case>.gif      for the READMEs (640 px wide)
    assets/demos/<case>.mp4      for the website (1280 x 720)
    assets/demos/<case>.jpg      the finished frame, the video's poster

Chinese and Spanish versions use .zh and .es suffixes. Needs Node.js 22+ and
FFmpeg. Set HYPERFRAMES to use a different CLI than the pinned one.
"""
from __future__ import annotations

import argparse
import json
import os
import shlex
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT / "demos"
OUT = ROOT / "assets" / "demos"
CLI = shlex.split(os.environ.get("HYPERFRAMES", "npx --yes hyperframes@0.10.46"))
SECONDS = 10
GIF_WIDTH = 640
GIF_FPS = 12


def run(cmd, **kw):
    done = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, **kw)
    if done.returncode:
        sys.exit(f"{' '.join(str(c) for c in cmd[:4])} failed:\n{done.stdout[-2000:]}\n{done.stderr[-2000:]}")
    return done


def main() -> int:
    demos = json.loads((ROOT / "data" / "cases.json").read_text(encoding="utf-8"))["demos"]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lang", choices=["en", "zh", "es"])
    parser.add_argument("scenes", nargs="*")
    args = parser.parse_args()
    only = set(args.scenes)
    unknown = only - {d["scene"] for d in demos}
    if unknown:
        sys.exit(f"No such scene: {sorted(unknown)}")
    OUT.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        for index, demo in enumerate(demos):
            if only and demo["scene"] not in only:
                continue
            for lang, suffix in (("en", ""), ("zh", ".zh"), ("es", ".es")):
                if args.lang and args.lang != lang:
                    continue
                name = demo["case"] + suffix
                master = Path(tmp) / f"{name}.mp4"
                start = index * SECONDS
                run([*CLI, "render", "--variables", json.dumps({"lang": lang}), "--start", start, "--end", start + SECONDS,
                     "--fps", 30, "--quality", "high", "-o", master], cwd=PROJECT)

                # Website: a small H.264 file that loops without sound.
                run(["ffmpeg", "-v", "error", "-y", "-i", master, "-an", "-c:v", "libx264", "-preset", "veryslow", "-crf", 30,
                     "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT / f"{name}.mp4"])
                # Its poster: the last frame, where the outcome is on screen.
                run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.2", "-i", master, "-frames:v", 1, "-update", 1,
                     "-q:v", 4, OUT / f"{name}.jpg"])
                # READMEs: a GIF with its own palette. Flat colours, so no dithering.
                scale = f"fps={GIF_FPS},scale={GIF_WIDTH}:-1:flags=lanczos"
                run(["ffmpeg", "-v", "error", "-y", "-i", master, "-filter_complex",
                     f"{scale},split[a][b];[a]palettegen=max_colors=96:stats_mode=diff[p];[b][p]paletteuse=dither=none:diff_mode=rectangle",
                     "-loop", 0, OUT / f"{name}.gif"])
                sizes = ", ".join(f"{ext} {(OUT / f'{name}.{ext}').stat().st_size // 1024} KB" for ext in ("gif", "mp4", "jpg"))
                print(f"{name}: {sizes}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
