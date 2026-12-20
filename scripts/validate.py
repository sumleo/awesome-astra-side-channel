#!/usr/bin/env python3
"""Validate data/cases.json, Markdown links/anchors, README/README.zh-CN parity,
and the showcase (videos, illustrations and the generated blocks that show them)."""

from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

LOOP_IDS = ["model", "model-code", "model-app", "standalone"]
HOW_TO = "see CONTRIBUTING.md#model-in-the-loop"


def github_heading_slug(text: str) -> str:
    slug = text.strip().lower()
    slug = re.sub(r"[^\w\s-]", "", slug)
    slug = re.sub(r"\s+", "-", slug)
    return slug


def collect_anchors(md_path: pathlib.Path) -> set[str]:
    text = md_path.read_text(encoding="utf-8")
    anchors = set(re.findall(r'<a\s+id=["\']([^"\']+)["\']', text))
    for line in text.splitlines():
        m = re.match(r"^#{1,6}\s+(.+)$", line)
        if m:
            anchors.add(github_heading_slug(m.group(1)))
    return anchors


def check_local_links(md_path: pathlib.Path, errors: list[str]) -> None:
    text = md_path.read_text(encoding="utf-8")
    # Match markdown links and images, and links and images written as HTML
    targets = re.findall(r"\[[^\]]*\]\(([^)\s]+)\)", text) + re.findall(r'(?:href|src)="([^"]+)"', text)
    for target in targets:
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        if target.startswith("#"):
            anchor = target[1:]
            if anchor not in collect_anchors(md_path):
                errors.append(f"{md_path.relative_to(ROOT)}: broken self-anchor #{anchor}")
            continue
        if target.startswith("../../issues"):
            continue
        path_part, _, anchor = target.partition("#")
        resolved = (md_path.parent / path_part).resolve()
        if not resolved.exists():
            errors.append(f"{md_path.relative_to(ROOT)}: missing target {target}")
            continue
        if anchor and resolved.is_file() and resolved.suffix == ".md":
            if anchor not in collect_anchors(resolved):
                errors.append(f"{md_path.relative_to(ROOT)}: broken anchor #{anchor} in {path_part}")


def check_showcase(data: dict, errors: list[str]) -> None:
    """The tests picked to open the README and the site, and what is shown for each."""
    import build_showcase

    case_ids = {c["id"] for c in data["cases"]}
    media_path = ROOT / "data" / "media.json"
    if not media_path.exists():
        errors.append("Missing data/media.json: run python3 scripts/fetch_media.py")
        return
    videos = json.loads(media_path.read_text(encoding="utf-8"))["videos"]
    for cid in sorted(set(videos) - case_ids):
        errors.append(f"data/media.json lists a video for an unknown case: {cid}")

    drawn = set()
    for demo in data.get("demos", []):
        cid = demo["case"]
        drawn.add(cid)
        if cid not in case_ids:
            errors.append(f'"demos" names an unknown case: {cid}')
        for suffix in (".gif", ".mp4", ".jpg", ".zh.gif", ".zh.mp4", ".zh.jpg"):
            if not (ROOT / "assets" / "demos" / (cid + suffix)).exists():
                errors.append(f"Missing assets/demos/{cid}{suffix}: run python3 scripts/render_demos.py")
        for key in ("alt", "alt_zh"):
            if not demo.get(key):
                errors.append(f'"demos" entry for {cid} has no {key} (the description read out by screen readers)')

    for cid in data.get("showcase", []):
        if cid not in case_ids:
            errors.append(f'"showcase" names an unknown case: {cid}')
        elif cid not in videos and cid not in drawn:
            errors.append(f'"showcase" case {cid} has neither an original video nor an illustration')

    if not errors:
        for path in build_showcase.stale():
            errors.append(f"{path.relative_to(ROOT)} is out of date: run python3 scripts/build_showcase.py")


def check_model_loop(data: dict, errors: list[str]) -> None:
    """Every test says whether a new recording has to go through the model."""
    labels = data.get("model_loop_labels", [])
    if [label.get("id") for label in labels] != LOOP_IDS:
        errors.append(f'"model_loop_labels" must list exactly {", ".join(LOOP_IDS)}, in that order')
    for label in labels:
        for key in ("label", "label_zh", "meaning", "meaning_zh"):
            if not label.get(key):
                errors.append(f'"model_loop_labels" entry {label.get("id")} has no {key}')
    for case in data["cases"]:
        cid, value = case["id"], case.get("model_loop")
        if value is None:
            errors.append(f"case {cid}: missing model_loop; pick one of {', '.join(LOOP_IDS)} ({HOW_TO})")
        elif value not in LOOP_IDS:
            errors.append(f'case {cid}: unknown model_loop "{value}"; pick one of {", ".join(LOOP_IDS)} ({HOW_TO})')
        elif value != "model" and not (case.get("model_loop_note") and case.get("model_loop_note_zh")):
            errors.append(
                f'case {cid}: "{value}" needs model_loop_note and model_loop_note_zh: '
                f"one line on what code, tool or app ({HOW_TO})"
            )


def loop_line(case: dict, labels: dict) -> str:
    """The line a case page carries under its **Models:** line."""
    line = f'- **Model in the loop:** [{labels[case["model_loop"]]["label"]}](../README.md#model-loop).'
    note = case.get("model_loop_note")
    return f"{line} {note}" if note else line


def check_case_pages(data: dict, errors: list[str]) -> None:
    """Each case page shows the same label as the data."""
    labels = {label["id"]: label for label in data.get("model_loop_labels", [])}
    pages = {c["id"]: c["file"] for c in data["categories"]}
    texts: dict[str, str] = {}
    for case in data["cases"]:
        if case.get("model_loop") not in labels:
            continue  # already reported by check_model_loop
        file = pages.get(case["category"])
        if file is None:
            continue  # unknown category is reported elsewhere
        if file not in texts:
            texts[file] = (ROOT / file).read_text(encoding="utf-8")
        entry = re.search(rf'<a id="{re.escape(case["id"])}"></a>\n(.*?)(?=\n<a id=|\Z)', texts[file], re.S)
        if not entry:
            errors.append(f"{file}: no entry for case {case['id']}")
            continue
        want = loop_line(case, labels)
        lines = [l for l in entry.group(1).splitlines() if l.startswith("- **Model in the loop:**")]
        if lines != [want]:
            errors.append(
                f"{file}#{case['id']}: the **Model in the loop:** line for this entry "
                f"(one line, under its **Models:** line) should read ({HOW_TO}):\n    {want}"
            )


def check_machine_datasets(data: dict, errors: list[str]) -> None:
    """Catch missing translations before the table generator falls back to English."""
    datasets = data.get("machine_datasets")
    if not isinstance(datasets, list) or not datasets:
        errors.append("Expected a non-empty machine_datasets list")
        return
    seen = set()
    for i, record in enumerate(datasets):
        label = f"machine_datasets[{i}]"
        if not isinstance(record, dict):
            errors.append(f"{label}: expected a dataset record")
            continue
        for key in ("name", "name_zh", "question", "question_zh", "control", "control_zh", "license"):
            value = record.get(key)
            if not isinstance(value, str) or not value.strip() or "|" in value or len(value.splitlines()) != 1:
                errors.append(f"{label}: expected a single table cell for {key}")
        url = record.get("url")
        if not isinstance(url, str) or not re.fullmatch(r"https://[^\s|()]+", url):
            errors.append(f"{label}: expected an HTTPS dataset link")
        elif url in seen:
            errors.append(f"{label}: duplicate dataset link {url}")
        else:
            seen.add(url)


def check_machine_images(data: dict, errors: list[str]) -> None:
    """The equipment panel pairs a robot photo with the printer models."""
    images = data.get("machine_images")
    if not isinstance(images, list) or len(images) != 2:
        errors.append("Expected two machine_images for the equipment panel")
        return
    for i, photo in enumerate(images):
        label = f"machine_images[{i}]"
        if not isinstance(photo, dict):
            errors.append(f"{label}: expected an image record")
            continue
        name = photo.get("file")
        if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9_-]+[.](jpg|png)", name):
            errors.append(f"{label}: expected a local JPG or PNG filename")
        elif not (ROOT / "assets" / "machines" / name).is_file():
            errors.append(f"{label}: missing assets/machines/{name}")
        for key in ("alt", "alt_zh", "credit", "credit_zh"):
            value = photo.get(key)
            if not isinstance(value, str) or not value.strip():
                errors.append(f"{label}: missing {key}")
        url = photo.get("url")
        if not isinstance(url, str) or not re.fullmatch(r"https://doi[.]org/10[.][0-9]+/[a-zA-Z0-9._/-]+", url):
            errors.append(f"{label}: expected a source DOI link")


def check_tables(errors: list[str]) -> None:
    """The README tables and label definitions are generated from the data."""
    import build_tables

    for path in build_tables.stale():
        errors.append(f"{path.relative_to(ROOT)} is out of date: run python3 scripts/build_tables.py")


def main() -> int:
    errors: list[str] = []

    data_path = ROOT / "data" / "cases.json"
    data = json.loads(data_path.read_text(encoding="utf-8"))

    cat_ids = {c["id"] for c in data["categories"]}
    for cat in data["categories"]:
        if not (ROOT / cat["file"]).exists():
            errors.append(f"Missing category page: {cat['file']}")

    seen_ids: set[str] = set()
    for case in data["cases"]:
        cid = case["id"]
        if cid in seen_ids:
            errors.append(f"Duplicate case id: {cid}")
        seen_ids.add(cid)
        if case["category"] not in cat_ids:
            errors.append(f"Unknown category {case['category']} on {cid}")
        if "vertexaisearch.cloud.google.com" in json.dumps(case):
            errors.append(f"Unresolved vertexaisearch URL in {cid}")

    check_machine_datasets(data, errors)
    check_machine_images(data, errors)
    check_model_loop(data, errors)
    check_case_pages(data, errors)
    check_showcase(data, errors)
    if not errors:
        check_tables(errors)

    # Check all markdown files
    md_files = [
        ROOT / "README.md",
        ROOT / "README.zh-CN.md",
        ROOT / "CONTRIBUTING.md",
        *sorted((ROOT / "cases").glob("*.md")),
        *sorted((ROOT / "assets").rglob("*.md")),
    ]
    for md in md_files:
        txt = md.read_text(encoding="utf-8")
        if "vertexaisearch.cloud.google.com" in txt:
            errors.append(f"Unresolved vertexaisearch URL in {md.relative_to(ROOT)}")
        check_local_links(md, errors)

    # Check README.md vs README.zh-CN.md parity
    en = (ROOT / "README.md").read_text(encoding="utf-8")
    zh = (ROOT / "README.zh-CN.md").read_text(encoding="utf-8")
    en_urls = set(re.findall(r"https?://[^\s\)\]>]+", en))
    zh_urls = set(re.findall(r"https?://[^\s\)\]>]+", zh))
    if en_urls != zh_urls:
        errors.append(f"EN/ZH URL mismatch: EN-only={en_urls - zh_urls}, ZH-only={zh_urls - en_urls}")

    en_rows = [l for l in en.splitlines() if l.startswith("| ") and not l.startswith("|---")]
    zh_rows = [l for l in zh.splitlines() if l.startswith("| ") and not l.startswith("|---")]
    if len(en_rows) != len(zh_rows):
        errors.append(f"EN/ZH table row count mismatch: EN={len(en_rows)} vs ZH={len(zh_rows)}")

    # Verify every URL in data/cases.json appears in README.md or cases/*.md
    all_md_text = en + "\n" + "\n".join(p.read_text(encoding="utf-8") for p in (ROOT / "cases").glob("*.md"))
    all_md_urls = set(re.findall(r"https?://[^\s\)\]>]+", all_md_text))
    json_urls = set(re.findall(r"https?://[^\s\"<>]+", json.dumps(data)))
    missing_from_md = json_urls - all_md_urls
    if missing_from_md:
        errors.append(f"URLs in data/cases.json missing from Markdown: {sorted(missing_from_md)}")

    if errors:
        for e in errors:
            print("ERROR:", e, file=sys.stderr)
        return 1

    print(
        f"Validation OK: {len(data['cases'])} cases, {len(data['coverage'])} coverage links, "
        f"{len(data['papers'])} papers, {len(data['machine_datasets'])} machine datasets, {len(json_urls)} unique external URLs, "
        f"{len(en_rows)} README table rows (EN/ZH parity verified)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
