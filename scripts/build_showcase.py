#!/usr/bin/env python3
"""Write the "Watch the tests" section of all READMEs, and the video cover
or illustration that opens each category page.

    python3 scripts/build_showcase.py          # rewrite the generated blocks
    python3 scripts/build_showcase.py --check  # fail if they are out of date

The rule for what is shown: the original video where a test has one,
an illustration where it does not. GitHub will not embed another site's
player, so in the READMEs "the original video" is its cover image, linked
to the post. The website plays the same videos in place.

Reads data/cases.json ("showcase" picks the tests, "demos" lists the
illustrations in assets/demos/) and data/media.json (which tests have a
video, and where its cover lives). Only the text between the
<!-- showcase:start --> / <!-- showcase:end --> markers (READMEs) and the
<!-- watch:start --> / <!-- watch:end --> markers (category pages) is touched.
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://sumleo.github.io/awesome-astra-side-channel/#watch"
COVERS = 6  # how many original videos the READMEs show; the website shows them all

TEXT = {
    "en": {
        "file": "README.md",
        "videos": "**Original videos.** Each cover opens the video where it was first posted. On the [website]({site}), {n} of the {total} tests play in place.",
        "drawn": "**No video, so illustrated.** These tests were published as posts or articles without a clip. The animations were drawn for this list from the reported setup and result. They are not footage.",
        "join": "Seen a test that is not here? [Add it](../../issues/new/choose).",
        "cover_alt": "Cover of the original video: {title}",
        "watch": "Watch on {where}",
        "illus": "Illustration",
        "post": "original post",
        "where": {"x": "X", "youtube": "YouTube", "bilibili": "Bilibili"},
    },
    "zh": {
        "file": "README.zh-CN.md",
        "videos": "**原视频。** 点封面跳到原帖看视频。在[网页版]({site})里,{total} 条测试中有 {n} 条可以直接播放。",
        "drawn": "**没有视频的,用动画示意。** 这些测试只发了帖子或文章,没有视频。动画是按原帖写的做法和结果为本列表画的,不是实拍。",
        "join": "看到这里没收录的测试?[提交上来](../../issues/new/choose)。",
        "cover_alt": "原视频封面:{title}",
        "watch": "去 {where} 看原视频",
        "illus": "示意动画",
        "post": "原帖",
        "where": {"x": "X", "youtube": "YouTube", "bilibili": "B 站"},
    },
    "es": {
        "file": "README.es.md",
        "videos": "**Vídeos originales.** Cada portada abre la publicación original. En la [web]({site}) puedes reproducir directamente {n} de las {total} pruebas.",
        "drawn": "**Pruebas sin vídeo.** Estas animaciones recrean las condiciones y los resultados descritos en publicaciones o artículos que no incluían grabaciones.",
        "join": "¿Falta alguna prueba? [Añádela](../../issues/new/choose).",
        "cover_alt": "Portada del vídeo original · {title}",
        "watch": "Ver en {where}",
        "illus": "Ilustración",
        "post": "publicación original",
        "where": {"x": "X", "youtube": "YouTube", "bilibili": "Bilibili"},
    },
}


def category_file(cat: dict, lang: str) -> str:
    path = cat["file"]
    return path.removesuffix(".md") + ".es.md" if lang == "es" else path


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def clock(seconds: int) -> str:
    return f"{seconds // 60}:{seconds % 60:02d}"


def table(cells: list[str], columns: int) -> str:
    width = 100 // columns
    rows = []
    for start in range(0, len(cells), columns):
        row = "\n".join(f'<td width="{width}%" valign="top">\n{cell}\n</td>' for cell in cells[start:start + columns])
        rows.append(f"<tr>\n{row}\n</tr>")
    return "<table>\n" + "\n".join(rows) + "\n</table>"


def readme_block(lang: str, data: dict, videos: dict) -> str:
    t = TEXT[lang]
    cases = {c["id"]: c for c in data["cases"]}
    pages = {c["id"]: category_file(c, lang) for c in data["categories"]}
    demos = {d["case"]: d for d in data["demos"]}

    def loc(obj, key):
        return obj.get(f"{key}_{lang}") or obj[key]

    covers, drawn = [], []
    for case_id in data["showcase"]:
        case = cases[case_id]
        notes = f'{pages[case["category"]]}#{case_id}'
        title, source = esc(loc(case, "title")), esc(case["source_url"])
        head = f'<b><a href="{notes}">{title}</a></b><br>'
        result = esc(loc(case, "short_result"))
        video = videos.get(case_id)
        if video and video.get("poster"):
            if len(covers) == COVERS:
                continue
            length = f' · {clock(video["seconds"])}' if video.get("seconds") else ""
            watch = t["watch"].format(where=t["where"][video["platform"]])
            covers.append(
                f'<a href="{source}"><img src="{esc(video["poster"])}" width="100%" alt="{esc(t["cover_alt"].format(title=loc(case, "title")))}"></a><br>\n'
                f"{head}\n"
                f'<sub>▶ <a href="{source}">{watch}</a>{length} · {result}</sub>'
            )
        elif case_id in demos:
            name = case_id + (f".{lang}" if lang != "en" else "")
            drawn.append(
                f'<a href="{notes}"><img src="assets/demos/{name}.gif" width="100%" alt="{esc(loc(demos[case_id], "alt"))}"></a><br>\n'
                f"{head}\n"
                f'<sub>{t["illus"]} · <a href="{source}">{t["post"]}</a> · {result}</sub>'
            )

    playable = sum(1 for c in data["cases"] if c["id"] in videos)
    site = SITE.replace("#watch", "es/#watch") if lang == "es" else SITE
    parts = [t["videos"].format(site=site, n=playable, total=len(data["cases"])), table(covers, 3)]
    if drawn:
        parts += [t["drawn"], table(drawn, 2)]
    parts.append(t["join"])
    return "\n\n".join(parts)


def page_block(case: dict, video: dict | None, demo: dict | None, lang: str = "en") -> str:
    """Open the category with the original cover when available, otherwise a demo."""
    t = TEXT[lang]
    title = case.get(f"title_{lang}") or case["title"]
    link = f'<a href="#{case["id"]}">{esc(title)}</a>'
    if video and video.get("poster"):
        where = t["where"][video["platform"]]
        watch = f"Ver el original en {where}" if lang == "es" else f"Watch the original on {where}"
        length = f' · {clock(video["seconds"])}' if video.get("seconds") else ""
        href, src = esc(case["source_url"]), esc(video["poster"])
        alt = t["cover_alt"].format(title=title)
        caption = f'▶ <a href="{href}">{watch}</a>{length} · {link}'
    elif demo and not video:
        href = "#" + case["id"]
        suffix = f".{lang}" if lang != "en" else ""
        src = f'../assets/demos/{case["id"]}{suffix}.gif'
        alt = demo.get(f"alt_{lang}") or demo["alt"]
        caption = (f"Ilustración de la prueba · {link}" if lang == "es" else
                   f"An illustration of {link}, drawn for this list. Not the original footage.")
    else:
        return ""
    return (
        f'<p align="center"><a href="{href}"><img src="{src}" width="640" alt="{esc(alt)}"></a></p>\n'
        f'<p align="center"><sub>{caption}</sub></p>'
    )


def category_media(data: dict, videos: dict, lang: str) -> dict[str, str]:
    cases = {c["id"]: c for c in data["cases"]}
    demos = {d["case"]: d for d in data["demos"]}
    media = {}
    for cid in data["showcase"]:
        case = cases[cid]
        if case["category"] not in media:
            media[case["category"]] = page_block(case, videos.get(cid), demos.get(cid), lang)
    return media


def splice(text: str, name: str, block: str, path: Path) -> str:
    """Replace what sits between the two markers, keeping the markers."""
    pattern = re.compile(rf"(<!-- {name}:start[^>]*-->\n).*?(\n<!-- {name}:end -->)", re.S)
    if not pattern.search(text):
        sys.exit(f"{path.relative_to(ROOT)}: no <!-- {name}:start --> ... <!-- {name}:end --> markers to fill.")
    return pattern.sub(lambda m: m.group(1) + "\n" + block + "\n" + m.group(2), text, count=1)


def stale() -> dict[Path, str]:
    """The files whose generated blocks no longer match the data, with the text they should hold."""
    data = json.loads((ROOT / "data" / "cases.json").read_text(encoding="utf-8"))
    videos = json.loads((ROOT / "data" / "media.json").read_text(encoding="utf-8"))["videos"]
    wanted = {}
    for lang, t in TEXT.items():
        path = ROOT / t["file"]
        wanted[path] = splice(path.read_text(encoding="utf-8"), "showcase", readme_block(lang, data, videos), path)
    media = category_media(data, videos, "en")
    for cat in data["categories"]:
        block = media.get(cat["id"])
        if block:
            path = ROOT / cat["file"]
            wanted[path] = splice(path.read_text(encoding="utf-8"), "watch", block, path)
    return {path: text for path, text in wanted.items() if path.read_text(encoding="utf-8") != text}


def main() -> int:
    todo = stale()
    if "--check" in sys.argv[1:]:
        for path in todo:
            print(f"ERROR: {path.relative_to(ROOT)} is out of date: run python3 scripts/build_showcase.py", file=sys.stderr)
        return 1 if todo else 0
    for path, text in todo.items():
        path.write_text(text, encoding="utf-8")
        print(f"updated {path.relative_to(ROOT)}")
    if not todo:
        print("Showcase blocks are up to date.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
