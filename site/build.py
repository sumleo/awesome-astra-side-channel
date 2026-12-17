#!/usr/bin/env python3
"""Build the GitHub Pages site into _site/.

    python3 site/build.py

Nothing on the page is typed in twice. Content comes from:

  data/cases.json   every test, the groups they belong to, coverage,
                    papers and related lists (English and Chinese), plus
                    which tests open the page ("showcase") and which have
                    an illustration ("demos", rendered into assets/demos/)
  data/media.json   where each test's original video lives, written by
                    scripts/fetch_media.py; the page plays it from there
  README.md and     the headline, the two intro paragraphs, the table
  README.zh-CN.md   of reproducible samples, the contributing rules and
                    the license line

To change what the page says, edit those files. This script only adds
the page furniture (labels, the explainer) kept in TEXT below, and it
needs nothing beyond Python 3.9+.

What it expects from a README:
  # Title              the site name
  > quote              the headline
  the first paragraphs the intro (links-only and "Marks:" lines are skipped)
  a ## section that links into assets/samples/   the samples table
  the last two ## sections                        contributing, then license
"""
from __future__ import annotations

import hashlib
import html
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
OUT = ROOT / "_site"

REPO_URL = "https://github.com/sumleo/awesome-astra-side-channel"
SITE_URL = "https://sumleo.github.io/awesome-astra-side-channel/"

SOURCES = {"en": "README.md", "zh": "README.zh-CN.md"}

# The mark on each case in data/cases.json, in the order the page lists them.
MARKS = {"\u2705": "ok", "\U0001F4CA": "data", "\U0001F3AC": "clip", "\u26A0": "warn", "\u274C": "miss"}

ICONS = {
    "ok": '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8.6l3.1 3.1L13 4.6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "data": '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 13V8.5M8 13V3M12.5 13V6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>',
    "clip": '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M5 3.2v9.6a.6.6 0 0 0 .9.5l7.7-4.8a.6.6 0 0 0 0-1L5.9 2.7a.6.6 0 0 0-.9.5z" fill="currentColor"/></svg>',
    "warn": '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 2.2l6.3 11.1H1.7z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M8 6.6v3" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><circle cx="8" cy="11.5" r="1" fill="currentColor"/></svg>',
    "miss": '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 4l8 8M12 4l-8 8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>',
}

# Page text that lives in neither the dataset nor the READMEs.
TEXT = {
    "en": {
        "html_lang": "en",
        "path": "",
        "other": "zh",
        "other_name": "中文",
        "other_code": "zh-Hans",
        "skip": "Skip to the tests",
        "browse": "See all {n} tests",
        "what": "What is a side channel?",
        "demo_alt": "Animation. A camera frame shows only the top half of a pen. Below the frame, where the camera cannot see, the pen writes Hello World.",
        "seen": "On camera",
        "trail": "The path the pen's top traced",
        "unseen": "Never on camera",
        "bubble_label": "Astra's answer",
        "bubble_text": "“Hello World”",
        "caption": "An illustration of [Kai's test](#kai-hello-world): the camera saw only his hand and the top half of the pen.",
        "explain_h": "The one-minute version",
        "q_side": "What is a side channel?",
        "a_side": "A way to learn a secret without ever seeing it. The answer itself is never filmed. What gets filmed or recorded is something around it: how the pen wobbles, how the keys sound, what glints in an eye. Working back from those clues to the answer is a side channel.",
        "q_list": "What is on this page?",
        "a_list": "{n} tests in {groups} groups, each linked to the original post. Every one says what the model was given, what was hidden from it, what happened, and what to be careful about.",
        "q_trust": "Is all of it true?",
        "marks_h": "Every test carries a mark",
        "marks_lead": "Of the {n} tests, {ok} {ok_have} been replicated by someone else. {clip} {clip_are} a single self-reported clip, and {warn} {warn_are} disputed or corrected.",
        "marks_hint": "Pick a mark to see only those tests.",
        "note": "Showing only “{label}”: {n} of {total} tests.",
        "clear": "Show all",
        "cats": "Jump to a group",
        "count": "{n} tests",
        "count_one": "1 test",
        "group_hidden": "Hidden from the model:",
        "given": "The model got",
        "kept": "Hidden from it",
        "caveat": "Caveat:",
        "models": "Models:",
        "source": "Original post",
        "more": "Show {n} more",
        "more_one": "Show 1 more",
        "reading_h": "Go deeper",
        "coverage_h": "Coverage and fact-checks",
        "papers_h": "Background papers",
        "papers_lead": "These attacks have been in the security literature for years, each built on a purpose-trained system. What is new is a general-purpose model attempting them from a prompt.",
        "related_h": "Related lists",
        "all_refs": "All {coverage} articles and {papers} papers",
        "submit": "Submit a test",
        "updated": "Data last updated {date}.",
        "built": "This page is built from [data/cases.json](data/cases.json) and the README. To change it, edit the list on [GitHub](.).",
        "site_nav": "Site",
        "watch_h": "Watch the tests",
        "watch_lead": "The original videos play right here, straight from X, YouTube and Bilibili. Where a test has no video, an illustration stands in.",
        "watch_count": "{n} of the {total} tests have an original video you can play on this page.",
        "play_label": "Play the original video from {where}: {title}",
        "open_on": "Open on {where}",
        "where_x": "X",
        "where_youtube": "YouTube",
        "where_bilibili": "Bilibili",
        "illus": "Illustration",
        "watch_here": "Watch here",
        "watch_close": "Close the video",
        "how_caption": "An illustration of {link}, not the original footage.",
    },
    "zh": {
        "html_lang": "zh-Hans",
        "path": "zh/",
        "other": "en",
        "other_name": "English",
        "other_code": "en",
        "skip": "跳到测试列表",
        "browse": "看全部 {n} 条测试",
        "what": "什么是侧信道?",
        "demo_alt": "动画:取景框里只拍到笔杆的上半截。框外镜头拍不到的地方,笔写下了 Hello World。",
        "seen": "镜头拍到的",
        "trail": "笔杆顶端划过的轨迹",
        "unseen": "镜头没拍到的",
        "bubble_label": "Astra 的回答",
        "bubble_text": "“Hello World”",
        "caption": "示意图,原型是 [Kai 的测试](#kai-hello-world):镜头里只有手和笔的上半截。",
        "explain_h": "一分钟看懂",
        "q_side": "什么是“侧信道”?",
        "a_side": "不直接看到答案,也能把答案弄到手的办法。答案本身没被拍到,被拍到、录到的是它周围的东西:笔杆怎么晃,键盘怎么响,眼球上有什么反光。顺着这些线索倒推出答案,就是侧信道。",
        "q_list": "这个页面有什么?",
        "a_list": "{n} 条测试,分成 {groups} 类,每条都附原帖链接。每条都写明:给了模型什么,没给它什么,结果怎样,要注意什么。",
        "q_trust": "这些都是真的吗?",
        "marks_h": "每条都有一个标记",
        "marks_lead": "{n} 条测试里,{ok} 条被别人复现过,{clip} 条只是一段自测视频,{warn} 条有争议或已被更正。",
        "marks_hint": "点一个标记,只看这一类。",
        "note": "只看“{label}”:{total} 条里的 {n} 条。",
        "clear": "显示全部",
        "cats": "跳到某一类",
        "count": "{n} 条",
        "count_one": "1 条",
        "group_hidden": "没给模型看的:",
        "given": "给了模型",
        "kept": "没给它",
        "caveat": "要注意:",
        "models": "涉及模型:",
        "source": "原帖",
        "more": "再看 {n} 条",
        "more_one": "再看 1 条",
        "reading_h": "想深入了解",
        "coverage_h": "报道与事实核查",
        "papers_h": "背景论文",
        "papers_lead": "这类攻击在安全领域的论文里已经存在多年,每一种都要专门训练一套系统。新的地方在于,现在是一个通用模型凭一句提示词就去尝试。",
        "related_h": "相关列表",
        "all_refs": "全部 {coverage} 篇报道和 {papers} 篇论文",
        "submit": "提交一个测试",
        "updated": "数据更新于 {date}。",
        "built": "本页由 [data/cases.json](data/cases.json) 和 README 自动生成。想改内容,请到 [GitHub](.) 上编辑列表。",
        "site_nav": "站点",
        "watch_h": "直接看测试",
        "watch_lead": "原视频就在这里播放,来自 X、YouTube 和 B 站。没有视频的测试,用示意动画代替。",
        "watch_count": "{total} 条测试里,有 {n} 条可以直接在本页播放原视频。",
        "play_label": "播放 {where} 上的原视频:{title}",
        "open_on": "去 {where} 看",
        "where_x": "X",
        "where_youtube": "YouTube",
        "where_bilibili": "B 站",
        "illus": "示意动画",
        "watch_here": "在这里看",
        "watch_close": "收起视频",
        "how_caption": "{link} 的示意动画,不是原视频。",
    },
}


# What each mark means, in plain words. The marks themselves are fixed by
# scripts/validate.py; a mark this table does not know still renders.
MARK_TEXT = {
    "en": {
        "ok": ("Replicated", "someone else got a similar result"),
        "data": ("Measured", "several trials, with counts"),
        "clip": ("Single clip", "one self-reported run"),
        "warn": ("Disputed", "failed reruns, a correction, or a fact-check"),
        "miss": ("Miss", "the model got it wrong"),
    },
    "zh": {
        "ok": ("已复现", "其他人得到了类似结果"),
        "data": ("有数据", "做了多次,给出了具体数字"),
        "clip": ("单条视频", "一次自测,自己报告的结果"),
        "warn": ("有争议", "复现失败、作者更正或被事实核查"),
        "miss": ("没猜中", "模型猜错了"),
    },
}


# ---------------------------------------------------------------- reading

def blocks(lines):
    """Group markdown lines into (kind, content) blocks."""
    out, para = [], []

    def flush():
        if para:
            out.append(("p", " ".join(para)))
            para.clear()

    def extend(kind, item):
        if out and out[-1][0] == kind:
            out[-1][1].append(item)
        else:
            out.append((kind, [item]))

    for raw in lines:
        s = raw.strip()
        numbered = re.match(r"^\d+\.\s+(.*)$", s)
        if not s:
            flush()
        elif s.startswith("# "):
            flush()
            out.append(("h1", s[2:].strip()))
        elif s.startswith(">"):
            flush()
            out.append(("quote", s.lstrip("> ").strip()))
        elif s.startswith("|"):
            flush()
            extend("table", [c.strip() for c in s.strip("|").split("|")])
        elif s.startswith("- "):
            flush()
            extend("ul", s[2:].strip())
        elif numbered:
            flush()
            extend("ol", numbered.group(1))
        else:
            para.append(s)
    flush()
    return out


def read_readme(text):
    """Pull the headline, intro and the three reused sections out of a README."""
    head, sections, cur = [], [], None
    for line in text.splitlines():
        if line.startswith("## "):
            cur = {"title": line[3:].strip(), "lines": []}
            sections.append(cur)
        elif cur is None:
            head.append(line)
        else:
            cur["lines"].append(line)

    doc = {"title": "", "tagline": "", "intro": [], "samples": None, "contribute": None, "license": None}
    for kind, content in blocks(head):
        if kind == "h1":
            doc["title"] = content
        elif kind == "quote":
            doc["tagline"] = content
        elif kind == "p":
            # Skip the language/navigation line, the legend of marks and images.
            if "](README" in content or "`\u2705`" in content or content.startswith("!["):
                continue
            doc["intro"].append(content)

    for sec in sections:
        sec["blocks"] = blocks(sec["lines"])
    if len(sections) >= 2:
        doc["contribute"], doc["license"] = sections[-2], sections[-1]
    for sec in sections[:-2]:
        if any("](assets/samples/" in line for line in sec["lines"]):
            doc["samples"] = sec
    return doc


# ------------------------------------------------------------- typography

def _protect_urls(md):
    """Swap link targets for placeholders so nothing below touches a URL."""
    urls = []

    def stash(m):
        urls.append(m.group(1))
        return f"]\x00{len(urls) - 1}\x00"

    return re.sub(r"\]\(([^)\s]+)\)", stash, md), urls


def _restore_urls(s, urls):
    return re.sub(r"\]\x00(\d+)\x00", lambda m: f"]({urls[int(m.group(1))]})", s)


def curl_quotes(s):
    """Turn straight double quotes into curly pairs, when they pair up."""
    if s.count('"') % 2:
        return s
    parts = s.split('"')
    out = parts[0]
    for i, part in enumerate(parts[1:]):
        out += ("\u201c" if i % 2 == 0 else "\u201d") + part
    return out


def polish_en(md):
    s, urls = _protect_urls(md)
    s = curl_quotes(s)
    s = re.sub(r"(?<=\w)'(?=\w)", "\u2019", s)
    return _restore_urls(s, urls)


def polish_zh(md):
    """Set Chinese punctuation full-width.

    The Chinese text in this repo is typed with half-width , : ; ( ) ?
    marks, which is fine on GitHub but reads cramped on a designed page.
    A mark followed by a space is left alone, and so is a comma or colon
    inside a number (1,000 or 12:30).
    """
    s, urls = _protect_urls(md)
    s = curl_quotes(s)
    # A full-width bracket carries its own space, so drop the typed one.
    s = re.sub(r" ?\(", "\uff08", s)
    s = re.sub(r"\) ?", "\uff09", s)
    # Keep the comma of a thousands separator (1,000), convert the rest.
    s = re.sub(r"(?<=\d),(?=\d{3}(?!\d))", "\x01", s)
    s = re.sub(r",(?! )", "\uff0c", s).replace("\x01", ",")
    s = re.sub(r"(?<!\d):(?![ /])|:(?![ /\d])", "\uff1a", s)
    s = re.sub(r"(?<=[^\x00-\x7f])\?|\?(?=[^\x00-\x7f])", "\uff1f", s)
    s = re.sub(r"(?<=[^\x00-\x7f])!|!(?=[^\x00-\x7f])", "\uff01", s)
    s = re.sub(r"(?<=[^\x00-\x7f]);|;(?=[^\x00-\x7f])", "\uff1b", s)
    return _restore_urls(s, urls)


POLISH = {"en": polish_en, "zh": polish_zh}


# -------------------------------------------------------------- rendering

def esc(s):
    return html.escape(str(s), quote=True)


def plain(md):
    """Markdown to plain text, for meta tags."""
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", md)
    return s.replace("**", "").replace("*", "")


def repo_link(target):
    """Turn a path written relative to the repo root into a GitHub URL."""
    if target.startswith("../../"):
        return f"{REPO_URL}/{target[6:]}"
    if target in ("", "."):
        return REPO_URL
    kind = "tree" if target.endswith("/") else "blob"
    return f"{REPO_URL}/{kind}/main/{target}"


def anchor(url, label, external=True):
    extra = ' target="_blank" rel="noopener"' if external else ""
    return f'<a href="{esc(url)}"{extra}>{label}</a>'


def _link(m):
    label, url = m.group(1), html.unescape(m.group(2))
    if url.startswith("#"):
        return anchor(url, label, external=False)
    if not re.match(r"^[a-z][a-z0-9+.-]*:", url):
        url = repo_link(url)
    return anchor(url, label)


def inline(md):
    s = esc(md)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", _link, s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*([^*\s][^*]*?)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return s


def render_blocks(bl, fix):
    out = []
    for kind, content in bl:
        if kind == "p":
            out.append(f"<p>{inline(fix(content))}</p>")
        elif kind in ("ul", "ol"):
            lis = "".join(f"<li>{inline(fix(i))}</li>" for i in content)
            out.append(f"<{kind}>{lis}</{kind}>")
    return "\n".join(out)


def render_samples(sec, fix):
    """The samples table becomes a list: name, what it tests, extra columns."""
    out = [f"<h3>{esc(fix(sec['title']))}</h3>"]
    for kind, content in sec["blocks"]:
        if kind == "p":
            out.append(f"<p>{inline(fix(content))}</p>")
        elif kind == "table" and len(content) > 2:
            header, rows = content[0], content[2:]
            items = []
            for row in rows:
                if len(row) < 2:
                    continue
                extra = "".join(
                    f'<span class="sub">{esc(fix(header[i] + ":"))} {inline(fix(cell))}</span>'
                    for i, cell in enumerate(row[2:], start=2) if i < len(header)
                )
                items.append(f'<li>{inline(fix(row[0]))}<span class="sub">{inline(fix(row[1]))}</span>{extra}</li>')
            out.append(f"<ul>{''.join(items)}</ul>")
    return "\n".join(out)


def headline(tagline):
    """Break the headline at its comma so each clause stays on one line."""
    m = re.match(r"^(.*?[,\uff0c])\s*(.*)$", tagline)
    if not m:
        return esc(tagline)
    return f"<span>{esc(m.group(1))}</span> <span>{esc(m.group(2))}</span>"


def render_page(lang, readme, data, template, version, videos):
    fix = POLISH[lang]
    t = {k: fix(v) for k, v in TEXT[lang].items()}
    marks = MARK_TEXT[lang]
    base = "../" if t["path"] else ""

    def loc(obj, key):
        """A field in the page's language, falling back to English."""
        value = obj.get(f"{key}_zh") if lang == "zh" else None
        return fix(str(value or obj.get(key, "")))

    def status_of(case):
        return MARKS.get(case["mark"].replace("\ufe0f", ""), "other")

    def label_of(key, case=None):
        if key in marks:
            return fix(marks[key][0])
        return case["mark"] if case else key

    def badge(key, case=None):
        icon = ICONS.get(key, "")
        return f'<span class="badge badge-{key}">{icon}{esc(label_of(key, case))}</span>'

    def count_text(n):
        return t["count_one"] if n == 1 else t["count"].format(n=n)

    cases, categories = data["cases"], data["categories"]
    total = len(cases)
    counts = {key: sum(1 for c in cases if status_of(c) == key) for key in marks}

    # --- video: the original where there is one, an illustration where not
    PLAY = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M5 3.2v9.6a.6.6 0 0 0 .9.5l7.7-4.8a.6.6 0 0 0 0-1L5.9 2.7a.6.6 0 0 0-.9.5z" fill="currentColor"/></svg>'
    by_id = {c["id"]: c for c in cases}
    # An illustration only stands in where there is no original video.
    demos = {d["case"]: d for d in data.get("demos", []) if d["case"] in by_id and d["case"] not in videos}
    suffix = ".zh" if lang == "zh" else ""

    def where(video):
        return t["where_" + video["platform"]]

    def clock(seconds):
        return f"{seconds // 60}:{seconds % 60:02d}"

    def play_attrs(case, video):
        """A link to the original that watch.js turns into a player in place."""
        return (
            f'href="{esc(case["source_url"])}" target="_blank" rel="noopener" '
            f'data-embed="{esc(video["platform"])}" data-id="{esc(video["id"])}" '
            f'data-ratio="{video.get("width", 16) / video.get("height", 9):.3f}" '
            f'data-open="{esc(t["open_on"].format(where=where(video)))}"'
        )

    def poster_link(case, video):
        label = t["play_label"].format(where=where(video), title=plain(loc(case, "title")))
        img = ""
        if video.get("poster"):
            img = f'<img src="{esc(video["poster"])}" alt="" loading="lazy" decoding="async" referrerpolicy="no-referrer">'
        length = f' · {clock(video["seconds"])}' if video.get("seconds") else ""
        return (
            f'<a class="play" {play_attrs(case, video)} aria-label="{esc(label)}">{img}'
            f'<span class="play-btn">{PLAY}</span>'
            f'<span class="play-where">{esc(where(video))}{length}</span></a>'
        )

    def loop(demo):
        name = demo["case"] + suffix
        return (
            f'<video data-loop autoplay muted loop playsinline preload="metadata" width="1280" height="720" '
            f'poster="{base}assets/demos/{esc(name)}.jpg" aria-label="{esc(loc(demo, "alt"))}">'
            f'<source src="{base}assets/demos/{esc(name)}.mp4" type="video/mp4"></video>'
        )

    shots = []
    for case_id in data.get("showcase", []):
        case = by_id.get(case_id)
        if not case:
            sys.exit(f'data/cases.json: "showcase" names a case that does not exist: {case_id}')
        kind = ""
        if case_id in videos:
            media = poster_link(case, videos[case_id])
        elif case_id in demos:
            media = loop(demos[case_id])
            kind = f'<span class="shot-kind">{esc(t["illus"])}</span>'
        else:
            sys.exit(f'data/cases.json: showcase case {case_id} has neither a video in data/media.json nor a demo.')
        key = status_of(case)
        shots.append(
            f'<li class="shot"><div class="shot-media">{media}</div>'
            f'<div class="shot-text"><p class="shot-tags">{badge(key, case)}{kind}</p>'
            f'<h3>{anchor("#" + case_id, inline(loc(case, "title")), external=False)}</h3>'
            f'<p>{inline(loc(case, "short_result"))}</p></div></li>'
        )
    watch = ""
    if shots:
        playable = sum(1 for c in cases if c["id"] in videos)
        watch = (
            '<section class="watch" id="watch"><div class="wrap">'
            f'<h2>{esc(t["watch_h"])}</h2>'
            f'<p class="watch-lead">{esc(t["watch_lead"])} {esc(t["watch_count"].format(n=playable, total=total))}</p>'
            f'<ul class="shots">{"".join(shots)}</ul></div></section>'
        )

    # --- the one-minute explainer
    intro = [fix(p) for p in readme["intro"]]
    qa = [
        (t["q_side"], esc(t["a_side"])),
        (t["q_list"], esc(t["a_list"].format(n=total, groups=len(categories)))),
    ]
    if len(intro) > 1:
        qa.append((t["q_trust"], inline(intro[1])))
    qa_html = "\n".join(f"<div><dt>{esc(q)}</dt><dd>{a}</dd></div>" for q, a in qa)

    # --- marks: a bar of how the tests split, and the legend as filters
    bar = "".join(
        f'<span class="fill-{key}" style="flex:{counts[key]}" title="{esc(label_of(key))}: {counts[key]}"></span>'
        for key in marks if counts[key]
    )
    legend_html = "\n".join(
        f'<li><button type="button" data-filter="{key}" data-label="{esc(label_of(key))}" data-count="{counts[key]}" aria-pressed="false">'
        f"{badge(key)}"
        f'<span class="legend-meaning">{esc(fix(meaning))}</span>'
        f'<span class="legend-count">{counts[key]}</span></button></li>'
        for key, (_, meaning) in marks.items()
    )

    def verb(n, one, many):
        return one if n == 1 else many

    marks_lead = t["marks_lead"].format(
        n=total, ok=counts["ok"], clip=counts["clip"], warn=counts["warn"],
        ok_have=verb(counts["ok"], "has", "have"),
        clip_are=verb(counts["clip"], "is", "are"),
        warn_are=verb(counts["warn"], "is", "are"),
    )

    # --- the groups of tests
    def render_case(case):
        key = status_of(case)
        who = ("\uff0c" if lang == "zh" else ", ").join(x for x in (loc(case, "author"), loc(case, "date")) if x)
        models = case.get("models") or []
        models_html = ""
        if models and models != ["GPT-6.3 Astra"]:
            joined = ("\u3001" if lang == "zh" else ", ").join(models)
            models_html = f'<p class="models">{esc(t["models"])} {esc(joined)}</p>'
        caveat = loc(case, "caveat")
        caveat_html = f'<p class="caveat"><strong>{esc(t["caveat"])}</strong> {inline(caveat)}</p>' if caveat else ""
        links = [anchor(case["source_url"], esc(t["source"]))]
        video = videos.get(case["id"])
        if video:
            links.insert(0, (
                f'<a class="watch-here" {play_attrs(case, video)} data-close="{esc(t["watch_close"])}">'
                f'{PLAY}<span>{esc(t["watch_here"])}</span></a>'
            ))
        links += [anchor(url, esc(fix(name))) for name, url in (case.get("more_links") or {}).items()]
        return (
            f'<li class="entry" id="{esc(case["id"])}" data-status="{key}">{badge(key, case)}'
            f'<div class="entry-body"><h3>{inline(loc(case, "title"))}</h3>'
            f'<p class="src">{esc(who)}</p>'
            '<dl class="setup">'
            f'<div><dt><i class="key-seen"></i>{esc(t["given"])}</dt><dd>{inline(loc(case, "given"))}</dd></div>'
            f'<div><dt><i class="key-unseen"></i>{esc(t["kept"])}</dt><dd>{inline(loc(case, "hidden"))}</dd></div>'
            "</dl>"
            f'<p class="result">{inline(loc(case, "result"))}</p>'
            f'{caveat_html}{models_html}<p class="links">{"".join(links)}</p></div></li>'
        )

    cats, groups = [], []
    for cat in categories:
        mine = [c for c in cases if c["category"] == cat["id"]]
        if not mine:
            continue
        featured = [c for c in mine if c.get("featured")] or mine
        rest = [c for c in mine if c not in featured]
        cats.append(f'<a href="#{esc(cat["id"])}" data-cat="{esc(cat["id"])}">{esc(loc(cat, "title"))} <span>{len(mine)}</span></a>')
        more = ""
        if rest:
            summary = t["more_one"] if len(rest) == 1 else t["more"].format(n=len(rest))
            more = (
                f'<details class="more"><summary>{esc(summary)}</summary>'
                f'<ul class="entries">{"".join(render_case(c) for c in rest)}</ul></details>'
            )
        intro = (
            f'<p class="group-verdict">{inline(loc(cat, "verdict"))}</p>'
            f'<p class="group-hidden"><i class="key-unseen"></i><span>{esc(t["group_hidden"])} {inline(loc(cat, "what_is_hidden"))}</span></p>'
        )
        demo = next((demos[c["id"]] for c in mine if c["id"] in demos), None)
        if demo:
            about = anchor("#" + demo["case"], inline(loc(by_id[demo["case"]], "title")), external=False)
            caption = esc(t["how_caption"]).replace("{link}", about)
            intro = (
                f'<div class="group-top"><div>{intro}</div>'
                f'<figure class="group-demo">{loop(demo)}<figcaption>{caption}</figcaption></figure></div>'
            )
        groups.append(
            f'<section class="group" id="{esc(cat["id"])}">'
            f'<div class="group-head"><h2>{esc(loc(cat, "title"))}</h2><span class="group-count">{count_text(len(mine))}</span></div>'
            f'{intro}'
            f'<ul class="entries">{"".join(render_case(c) for c in featured)}</ul>{more}</section>'
        )

    # --- further reading
    def pick(items):
        chosen = [i for i in items if i.get("featured")]
        return chosen or items

    coverage = "".join(
        f'<li>{anchor(c["url"], esc(loc(c, "title")))}<span class="sub">{inline(loc(c, "note"))}</span></li>'
        for c in pick(data.get("coverage", []))
    )
    papers = "".join(
        f'<li>{anchor(p["url"], esc(p["title"]))}'
        f'<span class="sub">{esc(p.get("authors", ""))}, {esc(p.get("venue", ""))} {esc(p.get("year", ""))}. {inline(loc(p, "note"))}</span></li>'
        for p in pick(data.get("papers", []))
    )
    related = "".join(
        f'<li>{anchor(r["url"], esc(r["name"]))}<span class="sub">{inline(loc(r, "note"))}</span></li>'
        for r in data.get("related_lists", [])
    )
    all_refs = anchor(
        repo_link("cases/references.md"),
        esc(t["all_refs"].format(coverage=len(data.get("coverage", [])), papers=len(data.get("papers", [])))),
    )
    reading = [
        f'<section class="read-block"><h3>{esc(t["coverage_h"])}</h3><ul>{coverage}</ul><p class="read-more">{all_refs}</p></section>',
        f'<section class="read-block"><h3>{esc(t["papers_h"])}</h3><p>{esc(t["papers_lead"])}</p><ul>{papers}</ul></section>',
    ]
    if readme["samples"]:
        reading.append(f'<section class="read-block">{render_samples(readme["samples"], fix)}</section>')
    if related:
        reading.append(f'<section class="read-block"><h3>{esc(t["related_h"])}</h3><ul>{related}</ul></section>')

    contribute, license_sec = readme["contribute"], readme["license"]
    footer = [render_blocks(license_sec["blocks"], fix)] if license_sec else []
    footer.append(f'<p>{esc(t["updated"].format(date=data.get("updated", "")))} {inline(t["built"])}</p>')

    redirect = ""
    if lang == "en":
        # Send Chinese-language browsers to /zh/ on their first visit.
        # Picking a language by hand (see app.js) turns this off.
        redirect = (
            "<script>try{if(!localStorage.getItem('lang')&&/^zh\\b/i.test(navigator.language||''))"
            "location.replace('zh/'+location.hash)}catch(e){}</script>"
        )

    title, tagline = fix(readme["title"]), fix(readme["tagline"])
    values = {
        "html_lang": t["html_lang"],
        "base": base,
        "version": version,
        "page_title": esc(f"{title} | {tagline}"),
        "og_title": esc(tagline),
        "description": esc(plain(intro[0]) if intro else tagline),
        "canonical": SITE_URL + t["path"],
        "url_en": SITE_URL,
        "url_zh": SITE_URL + "zh/",
        "site_url": SITE_URL,
        "repo_url": REPO_URL,
        "redirect": redirect,
        "site_name": esc(title),
        "home": "./",
        "other_href": "../" if lang == "zh" else "zh/",
        "other": t["other"],
        "other_name": t["other_name"],
        "other_code": t["other_code"],
        "h1": headline(tagline),
        "lede": inline(intro[0]) if intro else "",
        "browse": esc(t["browse"].format(n=total)),
        "caption": inline(t["caption"]),
        "watch": watch,
        "qa": qa_html,
        "bar": bar,
        "legend": legend_html,
        "marks_lead": esc(marks_lead),
        "note_template": esc(t["note"]),
        "total": str(total),
        "cats": "\n".join(cats),
        "groups": "\n".join(groups),
        "reading": "\n".join(reading),
        "contribute_title": esc(fix(contribute["title"])) if contribute else "",
        "contribute_body": render_blocks(contribute["blocks"], fix) if contribute else "",
        "issue_url": f"{REPO_URL}/issues/new/choose",
        "footer": "\n".join(footer),
    }
    for key in ("skip", "what", "demo_alt", "seen", "trail", "unseen", "bubble_label", "bubble_text",
                "explain_h", "marks_h", "marks_hint", "clear", "cats", "reading_h", "submit", "site_nav"):
        values["t_" + key] = esc(t[key])

    def fill(m):
        key = m.group(1)
        if key not in values:
            sys.exit(f"template.html uses an unknown placeholder: {{{{{key}}}}}")
        return values[key]

    return re.sub(r"\{\{(\w+)\}\}", fill, template)


def main():
    data = json.loads((ROOT / "data" / "cases.json").read_text(encoding="utf-8"))
    if not data.get("cases") or not data.get("categories"):
        sys.exit("data/cases.json: found no cases or no categories.")
    known = {c["id"] for c in data["categories"]}
    orphans = sorted({c["category"] for c in data["cases"]} - known)
    if orphans:
        sys.exit(f"data/cases.json: cases use categories that are not defined: {orphans}")

    readmes = {lang: read_readme((ROOT / name).read_text(encoding="utf-8")) for lang, name in SOURCES.items()}
    for lang, doc in readmes.items():
        if not doc["tagline"] or not doc["intro"]:
            sys.exit(f"{SOURCES[lang]}: could not find the headline quote or the intro paragraph.")

    media_path = ROOT / "data" / "media.json"
    videos = json.loads(media_path.read_text(encoding="utf-8")).get("videos", {}) if media_path.exists() else {}

    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(SITE / "assets", OUT / "assets")
    # The illustrations: the page uses the MP4s and their posters. The
    # GIFs in the same folder are for the READMEs and stay behind.
    (OUT / "assets" / "demos").mkdir(exist_ok=True)
    for demo in data.get("demos", []):
        if demo["case"] in videos:
            continue  # the original video is shown instead
        for suffix in (".mp4", ".jpg", ".zh.mp4", ".zh.jpg"):
            source = ROOT / "assets" / "demos" / (demo["case"] + suffix)
            if not source.exists():
                sys.exit(f"assets/demos/{source.name} is missing: run python3 scripts/render_demos.py")
            shutil.copy2(source, OUT / "assets" / "demos" / source.name)

    digest = hashlib.sha256()
    for name in ("style.css", "watch.css", "app.js", "watch.js"):
        digest.update((SITE / "assets" / name).read_bytes())
    version = digest.hexdigest()[:8]

    template = (SITE / "template.html").read_text(encoding="utf-8")
    for lang, doc in readmes.items():
        page = render_page(lang, doc, data, template, version, videos)
        target = OUT / TEXT[lang]["path"] / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page, encoding="utf-8")
        print(f"{target.relative_to(ROOT)}: {len(data['cases'])} tests in {len(data['categories'])} groups")


if __name__ == "__main__":
    main()
