#!/usr/bin/env python3
"""Generate the English and Spanish overview diagrams from data/cases.json."""

from __future__ import annotations

import json
import pathlib
from html import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "cases.json"
ASSETS_DIR = ROOT / "assets"


def generate_overview_svg(data: dict, lang: str = "en") -> None:
    cats = [c for c in data["categories"] if c["id"] != "same-wave"]
    cases = data["cases"]

    rows = []
    for cat in cats:
        items = [c for c in cases if c["category"] == cat["id"]]
        rows.append((cat["title_es" if lang == "es" else "title"], len(items)))

    max_total = max(r[1] for r in rows) if rows else 1
    width = 700
    bar_x = 228
    bar_max_w = 415
    row_start_y = 180
    row_h = 26
    height = row_start_y + len(rows) * row_h + 44

    # Colorblind-safe palette on opaque light card (works cleanly on GitHub Light & Dark)
    c_bg = "#FFFFFF"
    c_border = "#E2E8F0"
    c_text = "#0F172A"
    c_muted = "#475569"
    c_box = "#F8FAFC"
    c_accent = "#0F766E"  # teal

    heading = "How Astra side-channel demos usually work"
    subhead = "Most hits combine tool-driven signal extraction with strong language priors, not raw end-to-end perception."
    chart = "Cataloged side-channel cases by category"
    excluded = sum(1 for c in cases if c["category"] == "same-wave")
    footer = f'Generated from data/cases.json (excludes {excluded} non-side-channel "same wave" cases). CC0 1.0.'
    if lang == "es":
        heading = "Cómo suelen funcionar las pruebas de canales laterales con Astra"
        subhead = "La mayoría de los aciertos combinan herramientas de análisis de señales con patrones del idioma."
        chart = "Casos de canales laterales por categoría"
        footer = f"Fuente: data/cases.json. Se excluyen {excluded} casos con indicios directos. CC0 1.0."

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Helvetica, Arial, sans-serif">',
        f'  <rect x="0.5" y="0.5" width="{width-1}" height="{height-1}" rx="10" fill="{c_bg}" stroke="{c_border}" />',
        f'  <text x="20" y="32" font-size="14.5" font-weight="700" fill="{c_text}">{heading}</text>',
        f'  <text x="20" y="51" font-size="11.5" fill="{c_muted}">{subhead}</text>',
    ]

    steps = [
        ("1. Raw Input", "Video + audio stream", "Pen shaft, key clicks"),
        ("2. Signal Extract", "Python + FFmpeg", "Track rod, 4-12k STFT"),
        ("3. Search / Tools", "Brute-force / OSS", "Re-pixelate, lip tools"),
        ("4. Language Prior", "LLM completion", "Poems, short phrases"),
    ]
    if lang == "es":
        steps = [
            ("1. Grabación", "Vídeo y audio", "Bolígrafo, teclas"),
            ("2. Extraer señales", "Python y FFmpeg", "Trayectoria, STFT 4–12 kHz"),
            ("3. Buscar coincidencias", "Herramientas abiertas", "Pixelado, lectura de labios"),
            ("4. Contexto lingüístico", "El modelo completa", "Poemas, frases cortas"),
        ]
    box_w = 152
    gap = 17
    for idx, (title, sub1, sub2) in enumerate(steps):
        x = 20 + idx * (box_w + gap)
        y = 68
        svg.append(f'  <rect x="{x}" y="{y}" width="{box_w}" height="68" rx="6" fill="{c_box}" stroke="{c_border}" />')
        svg.append(f'  <text x="{x+10}" y="{y+21}" font-size="11.5" font-weight="700" fill="{c_text}">{title}</text>')
        svg.append(f'  <text x="{x+10}" y="{y+39}" font-size="10.5" fill="{c_accent}" font-weight="600">{sub1}</text>')
        svg.append(f'  <text x="{x+10}" y="{y+55}" font-size="10" fill="{c_muted}">{sub2}</text>')
        if idx < len(steps) - 1:
            ax1 = x + box_w + 3
            ax2 = x + box_w + gap - 3
            ay = y + 34
            svg.append(f'  <line x1="{ax1}" y1="{ay}" x2="{ax2}" y2="{ay}" stroke="#94A3B8" stroke-width="1.5" />')
            svg.append(f'  <polygon points="{ax2},{ay} {ax2-5},{ay-3.5} {ax2-5},{ay+3.5}" fill="#94A3B8" />')

    # How many cases each category holds
    svg.append(f'  <text x="20" y="165" font-size="13.5" font-weight="700" fill="{c_text}">{chart} (n={sum(r[1] for r in rows)})</text>')

    for idx, (label, tot) in enumerate(rows):
        y = row_start_y + idx * row_h
        svg.append(f'  <text x="20" y="{y+15}" font-size="11.5" fill="{c_text}">{escape(label)}</text>')
        svg.append(f'  <rect x="{bar_x}" y="{y+3}" width="{bar_max_w}" height="15" rx="3" fill="#F1F5F9" />')
        w = max(4.0, (tot / max_total) * bar_max_w)
        svg.append(f'  <rect x="{bar_x}" y="{y+3}" width="{w:.1f}" height="15" rx="3" fill="{c_accent}" />')
        svg.append(f'  <text x="{bar_x + w + 8:.1f}" y="{y+15}" font-size="11" font-weight="600" fill="{c_muted}">{tot}</text>')

    svg.append(f'  <text x="20" y="{height-14}" font-size="10" fill="#94A3B8">{footer}</text>')
    svg.append("</svg>")
    filename = "overview.es.svg" if lang == "es" else "overview.svg"
    (ASSETS_DIR / filename).write_text("\n".join(svg) + "\n", encoding="utf-8")


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    generate_overview_svg(data)
    generate_overview_svg(data, "es")
    print("Generated assets/overview.svg and assets/overview.es.svg")


if __name__ == "__main__":
    main()
