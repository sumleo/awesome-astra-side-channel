#!/usr/bin/env python3
"""Write the README tables and the "Model in the loop" blocks from data/cases.json.

    python3 scripts/build_tables.py          # rewrite the generated blocks
    python3 scripts/build_tables.py --check  # fail if they are out of date

Also generate cases/*.es.md in full. Elsewhere only update marked blocks:

  README.md, README.zh-CN.md and README.es.md
    <!-- glance:start -->      the "At a glance" table, one row per category
    <!-- model-loop:start -->  what each "Model in the loop" label means, with counts
    <!-- machines:start -->    public data for machine comparisons, outside the case counts
    <!-- cases:start -->       each category's featured tests, with the label column
    <!-- references:start -->  selected references in README.es.md
  CONTRIBUTING.md and CONTRIBUTING.es.md
    <!-- model-loop:start -->  the label definitions, so collaborators read the same words
"""
from __future__ import annotations

import html
import json
import sys
from pathlib import Path

from build_showcase import category_file, category_media, splice

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = 3  # linked examples per label in the "Model in the loop" table, one per category

TEXT = {
    "en": {
        "file": "README.md",
        "machine_intro": "What could a recording reveal about a machine? These public datasets support the comparisons below. These are research questions, separate from the model test counts.",
        "machine_images": "KR3 R540 in the load experiment, from {}. A1 mini and P1P in a separate study, from {}.",
        "machine_head": "| Public dataset | Signal → hidden state | What to control |\n|---|---|---|",
        "glance_head": "| Category | What is hidden | Cases | Summary | Details |\n|---|---|---:|---|---|",
        "cases_head": "| Test | Input | Result & caveat | [Model in the loop](#model-loop) |\n|---|---|---|---|",
        "notes": "notes",
        "more": "+ {n} more cases in [{file}]({file}).",
        "more_one": "+ 1 more case in [{file}]({file}).",
        "loop_intro": "Does each new recording have to go through the model? Each test is tagged with what its source reported. The tag does not rate whether the result holds up.",
        "loop_head": "| Label | What it means | Tests | Examples |\n|---|---|---:|---|",
        "loop_total": "Tests that need the model for every new recording: {inside} of {total}.",
    },
    "zh": {
        "file": "README.zh-CN.md",
        "machine_intro": "一段记录能透露机器的哪些信息? 以下公开数据集可用于设计对照实验。这些问题不计入模型测试总数。",
        "machine_images": "负载实验中的 KR3 R540 见 {}。另一项研究中的 A1 mini 与 P1P 打印机见 {}。",
        "machine_head": "| 公开数据集 | 信号 → 隐藏状态 | 对照条件 |\n|---|---|---|",
        "glance_head": "| 类别 | 隐藏了什么 | 条目数 | 小结 | 详情页 |\n|---|---|---:|---|---|",
        "cases_head": "| 测试 | 输入 | 结果与局限 | [模型要一直参与](#model-loop) |\n|---|---|---|---|",
        "notes": "详情",
        "more": "+ 另有 {n} 条同类测试与补充记录见 [{file}]({file})。",
        "more_one": "+ 另有 1 条同类测试与补充记录见 [{file}]({file})。",
        "loop_intro": "每段新的录像或录音都要交给模型吗?每条测试按来源报告的做法标注。这个标注不评价结果是否可靠。",
        "loop_head": "| 标注 | 含义 | 条数 | 例子 |\n|---|---|---:|---|",
        "loop_total": "每段新的录像或录音都要交给模型的测试:{inside} 条,共 {total} 条。",
    },
    "es": {
        "file": "README.es.md",
        "machine_intro": "¿Qué puede revelar una grabación sobre una máquina? Estos datos públicos permiten hacer comparaciones controladas. Las preguntas de investigación se presentan por separado y quedan fuera del recuento de pruebas con modelos.",
        "machine_images": "KR3 R540 en el experimento de carga, según {}. A1 mini y P1P en otro estudio, según {}.",
        "machine_head": "| Datos públicos | Señal → estado oculto | Variables que controlar |\n|---|---|---|",
        "glance_head": "| Categoría | Qué se oculta | Casos | Resumen | Detalles |\n|---|---|---:|---|---|",
        "cases_head": "| Prueba | Entrada | Resultado y limitaciones | [¿Interviene el modelo?](#model-loop) |\n|---|---|---|---|",
        "notes": "detalles",
        "more": "+ Otros {n} casos en [{file}]({file}).",
        "more_one": "+ Otro caso en [{file}]({file}).",
        "loop_intro": "¿Hay que enviar cada nueva grabación al modelo? La etiqueta refleja lo que describe la fuente. No evalúa la fiabilidad del resultado.",
        "loop_head": "| Etiqueta | Significado | Pruebas | Ejemplos |\n|---|---|---:|---|",
        "loop_total": "En {inside} de las {total} pruebas, cada grabación nueva requiere el modelo.",
    },
}


def loc(obj: dict, key: str, lang: str) -> str:
    """A field in the given language, falling back to English."""
    return obj.get(f"{key}_{lang}") or obj[key]


def glance_block(lang: str, data: dict) -> str:
    rows = []
    for cat in data["categories"]:
        n = sum(1 for c in data["cases"] if c["category"] == cat["id"])
        name = category_file(cat, lang).rsplit("/", 1)[-1]
        rows.append(
            f'| [{loc(cat, "title", lang)}](#{cat["id"]}) | {loc(cat, "what_is_hidden", lang)} | {n} '
            f'| {loc(cat, "verdict", lang)} | [{name}]({category_file(cat, lang)}) |'
        )
    return TEXT[lang]["glance_head"] + "\n" + "\n".join(rows)


def loop_block(lang: str, data: dict) -> str:
    t = TEXT[lang]
    pages = {c["id"]: category_file(c, lang) for c in data["categories"]}
    rows = []
    for label in data["model_loop_labels"]:
        mine = [c for c in data["cases"] if c["model_loop"] == label["id"]]
        mine.sort(key=lambda c: not c.get("featured"))  # stable: featured tests first
        picked, seen = [], set()
        for c in mine:
            if c["category"] not in seen:
                picked.append(c)
                seen.add(c["category"])
            if len(picked) == EXAMPLES:
                break
        examples = " · ".join(
            f'[{loc(c, "title", lang)}]({pages[c["category"]]}#{c["id"]})' for c in picked
        )
        rows.append(f'| {loc(label, "label", lang)} | {loc(label, "meaning", lang)} | {len(mine)} | {examples} |')
    total = len(data["cases"])
    inside = sum(1 for c in data["cases"] if c["model_loop"] != "standalone")
    return "\n\n".join([
        t["loop_intro"],
        t["loop_head"] + "\n" + "\n".join(rows),
        t["loop_total"].format(inside=inside, total=total),
    ])


def cases_block(lang: str, data: dict) -> str:
    t = TEXT[lang]
    labels = {label["id"]: label for label in data["model_loop_labels"]}
    parts = []
    for cat in data["categories"]:
        mine = [c for c in data["cases"] if c["category"] == cat["id"]]
        shown = [c for c in mine if c.get("featured")]
        section = [f'<a id="{cat["id"]}"></a>\n### {loc(cat, "title", lang)}', loc(cat, "verdict", lang)]
        if shown:
            rows = [
                f'| [{loc(c, "title", lang)}]({c["source_url"]}) · [{t["notes"]}]({category_file(cat, lang)}#{c["id"]}) '
                f'| {loc(c, "short_input", lang)} | {loc(c, "short_result", lang)} '
                f'| {loc(labels[c["model_loop"]], "label", lang)} |'
                for c in shown
            ]
            section.append(t["cases_head"] + "\n" + "\n".join(rows))
        rest = len(mine) - len(shown)
        if rest:
            section.append(t["more_one" if rest == 1 else "more"].format(n=rest, file=category_file(cat, lang)))
        parts.append("\n\n".join(section))
    return "\n\n".join(parts)


def machines_block(lang: str, data: dict) -> str:
    rows = [
        f'| [{loc(d, "name", lang)}]({d["url"]}) ({d["license"]}) '
        f'| {loc(d, "question", lang)} | {loc(d, "control", lang)} |'
        for d in data["machine_datasets"]
    ]
    # Match the two images in height while allowing them to shrink on phones.
    images = " ".join(
        f'<img src="assets/machines/{photo["file"]}" width="{width}%" alt="{html.escape(loc(photo, "alt", lang))}">'
        for photo, width in zip(data["machine_images"], (22, 45))
    )
    credits = [f'[{loc(photo, "credit", lang)}]({photo["url"]})' for photo in data["machine_images"]]
    caption = TEXT[lang]["machine_images"].format(*credits)
    return "\n\n".join([
        TEXT[lang]["machine_intro"], f'<p align="center">{images}</p>',
        caption + " [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).",
        "\n".join([TEXT[lang]["machine_head"], *rows]),
    ])


def contributing_block(data: dict, lang: str) -> str:
    heading = "Etiqueta | Significado" if lang == "es" else "Shown as | What it means"
    rows = [
        f'| `{label["id"]}` | {label["label"]} / {label["label_zh"]} / {label["label_es"]} | {loc(label, "meaning", lang)} |'
        for label in data["model_loop_labels"]
    ]
    return f"| `model_loop` | {heading} |\n|---|---|---|\n" + "\n".join(rows)


def spanish_references(data: dict, featured: bool) -> str:
    def selected(items):
        return [r for r in items if not featured or r.get("featured")]

    coverage = [
        f'| [{r["title_es"]}]({r["url"]}) | {r["note_es"]} |'
        for r in selected(data["coverage"])
    ]
    papers = [
        f'| [{r["title"]}]({r["url"]}) | {r["authors"]} ({r["venue"]} {r["year"]}) | {r["note_es"]} |'
        for r in selected(data["papers"])
    ]
    related = [f'- [{r["name"]}]({r["url"]}) — {r["note_es"]}' for r in data["related_lists"]]
    intro = (
        f'Consulta [todas las referencias](cases/references.es.md) para ver los '
        f'{len(data["coverage"])} artículos y los {len(data["papers"])} estudios.'
        if featured else '# Referencias\n\n[Volver a la lista](../README.es.md) · [English](references.md)'
    )
    return "\n\n".join([
        intro,
        "| Artículo o verificación | Conclusión |\n|---|---|\n" + "\n".join(coverage),
        "| Estudio | Autoría y publicación | Tema |\n|---|---|---|\n" + "\n".join(papers),
        "## Listas relacionadas", "\n".join(related),
    ])


def spanish_category(cat: dict, data: dict, media: str) -> str:
    cases = [c for c in data["cases"] if c["category"] == cat["id"]]
    labels = {row["id"]: row["label_es"] for row in data["model_loop_labels"]}
    index = [f'| [{c["title_es"]}](#{c["id"]}) | {c["short_input_es"]} | {c["short_result_es"]} |' for c in cases]
    parts = [
        f'# {cat["title_es"]}',
        f'[Volver a la lista](../README.es.md#{cat["id"]}) · [English]({Path(cat["file"]).name})',
        cat["verdict_es"],
        "| Prueba | Entrada | Resultado y limitaciones |\n|---|---|---|\n" + "\n".join(index),
    ]
    if media:
        parts.insert(2, media)
    for c in cases:
        cid = c["id"]
        parts.append(f'<a id="{cid}"></a>\n## {c["title_es"]}')
        links = [f'[{name}]({url})' for name, url in c.get("more_links_es", {}).items()]
        source = f'[Publicación original]({c["source_url"]}) · {loc(c, "author", "es")} · {c["date_es"]}'
        parts.append(" · ".join([source, *links]))
        loop = labels[c["model_loop"]]
        if c.get("model_loop_note_es"):
            loop += ". " + c["model_loop_note_es"]
        parts.append("\n".join([
            f'- **Modelos** · {", ".join(c.get("models_es", c["models"]))}',
            f'- [¿Interviene el modelo?](../README.es.md#model-loop) · {loop}',
            f'- **Qué recibió** · {c["given_es"]}',
            f'- **Qué se ocultó** · {c["hidden_es"]}',
            f'- **Resultado** · {c["result_es"]}',
            f'- **Limitaciones** · {c["caveat_es"]}',
        ]))
    return "\n\n".join(parts)


def wanted() -> dict[Path, str]:
    """Each file with its generated blocks filled in from the data."""
    data = json.loads((ROOT / "data" / "cases.json").read_text(encoding="utf-8"))
    known = {label["id"] for label in data.get("model_loop_labels", [])}
    bad = [c["id"] for c in data["cases"] if c.get("model_loop") not in known]
    if bad:
        sys.exit(f"cases without a known model_loop: {', '.join(bad)}; run python3 scripts/validate.py for details")
    out = {}
    for lang, t in TEXT.items():
        path = ROOT / t["file"]
        text = path.read_text(encoding="utf-8")
        text = splice(text, "glance", glance_block(lang, data), path)
        text = splice(text, "model-loop", loop_block(lang, data), path)
        text = splice(text, "cases", cases_block(lang, data), path)
        text = splice(text, "machines", machines_block(lang, data), path)
        if lang == "es":
            text = splice(text, "references", spanish_references(data, True), path)
        out[path] = text
    for lang, name in (("en", "CONTRIBUTING.md"), ("es", "CONTRIBUTING.es.md")):
        path = ROOT / name
        out[path] = splice(path.read_text(encoding="utf-8"), "model-loop", contributing_block(data, lang), path)
    videos = json.loads((ROOT / "data/media.json").read_text(encoding="utf-8"))["videos"]
    media = category_media(data, videos, "es")
    header = "<!-- Generado por scripts/build_tables.py a partir de data/cases.json -->\n"
    for cat in data["categories"]:
        out[ROOT / category_file(cat, "es")] = header + spanish_category(cat, data, media.get(cat["id"], "")) + "\n"
    out[ROOT / "cases/references.es.md"] = header + spanish_references(data, False) + "\n"
    return out


def stale() -> dict[Path, str]:
    """The files whose generated blocks no longer match the data, with the text they should hold."""
    return {path: text for path, text in wanted().items() if not path.exists() or path.read_text(encoding="utf-8") != text}


def main() -> int:
    todo = stale()
    if "--check" in sys.argv[1:]:
        for path in todo:
            print(f"ERROR: {path.relative_to(ROOT)} is out of date: run python3 scripts/build_tables.py", file=sys.stderr)
        return 1 if todo else 0
    for path, text in todo.items():
        path.write_text(text, encoding="utf-8")
        print(f"updated {path.relative_to(ROOT)}")
    if not todo:
        print("Tables are up to date.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
