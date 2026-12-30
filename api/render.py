#!/usr/bin/env python3
"""Render the SVG graphics for the profile README.

Quiet dark cards with one warm amber accent: large type, generous spacing,
and only the numbers that matter. Every card is a self-contained SVG so
GitHub's image proxy serves it without external fonts or scripts.
"""
from pathlib import Path

from content import PRS, PROJECTS

W = 880

BG_TOP = "#0c1519"
BG_BOTTOM = "#070b0e"
PANEL = "#0d161a"
BORDER = "#1c2a31"
HAIR = "#1a282e"
TEXT = "#f1f5f1"
SUB = "#a8b6af"
MUTED = "#82938c"
AMBER = "#f3b15d"
AMBER_HI = "#ffd7a3"
STEEL = "#3d5762"

FONT_SANS = "ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, 'SF Mono', SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

BASE_CSS = f"""
  .sans {{ font-family: {FONT_SANS}; }}
  .mono {{ font-family: {FONT_MONO}; }}
  .lbl {{ font-family: {FONT_MONO}; font-size: 11.5px; letter-spacing: 1.3px; font-weight: 600; }}
  .note {{ font-family: {FONT_MONO}; font-size: 11px; letter-spacing: .2px; font-weight: 500; }}
  .met {{ font-family: {FONT_SANS}; font-weight: 800; letter-spacing: -1.4px; }}
  .title {{ font-family: {FONT_SANS}; font-weight: 800; letter-spacing: -.8px; }}
  .growx {{ animation: growx 1s cubic-bezier(.2,.8,.2,1) both; }}
  .draw {{ animation: dash 8s linear infinite; }}
  @keyframes growx {{ from {{ transform: scaleX(0) }} to {{ transform: scaleX(1) }} }}
  @keyframes dash {{ to {{ stroke-dashoffset: -160 }} }}
  @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
"""


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def svg(w, h, aria, defs, body):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(aria)}">
<title>{esc(aria)}</title>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{BG_TOP}"/>
    <stop offset="1" stop-color="{BG_BOTTOM}"/>
  </linearGradient>
  <clipPath id="frame"><rect width="{w}" height="{h}" rx="24"/></clipPath>
  {defs}
</defs>
<style>{BASE_CSS}</style>
<rect width="{w}" height="{h}" rx="24" fill="url(#bg)"/>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="23.5" fill="none" stroke="{BORDER}"/>
{body}
</svg>
"""


def card(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{PANEL}" stroke="{BORDER}"/>'


def render_hero(stats):
    h = 300
    oss = stats.get("oss_merged", 5)
    prod = stats.get("production_prs", "21+")

    rays = []
    for i in range(9):
        tx = 598 + i * 30
        midx = (748 + tx) / 2 + 12
        amber = i in (1, 4, 7)
        col = AMBER if amber else "#2b434c"
        op = ".26" if amber else ".38"
        cls = ' class="draw"' if amber else ""
        rays.append(
            f'<path d="M748 102 Q {midx:.1f} 172 {tx} 250" fill="none" stroke="{col}" '
            f'stroke-width="{1.2 if amber else 1}" opacity="{op}"{cls}/>'
        )

    defs = f"""
  <radialGradient id="hglow" cx="50%" cy="50%" r="50%">
    <stop offset="0" stop-color="{AMBER}" stop-opacity=".24"/>
    <stop offset=".55" stop-color="{AMBER}" stop-opacity=".06"/>
    <stop offset="1" stop-color="{AMBER}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="cusp" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{AMBER}" stop-opacity=".12"/>
    <stop offset=".5" stop-color="{AMBER_HI}"/>
    <stop offset="1" stop-color="{AMBER}" stop-opacity=".16"/>
  </linearGradient>
"""
    art = f"""
<g clip-path="url(#frame)">
  <circle cx="752" cy="136" r="164" fill="url(#hglow)"/>
  {''.join(rays)}
  <g transform="rotate(-20 752 118)">
    <ellipse cx="752" cy="118" rx="148" ry="50" fill="none" stroke="#20343c" stroke-width="1"/>
    <ellipse cx="752" cy="118" rx="110" ry="35" fill="none" stroke="#1a2b31" stroke-width="1"/>
  </g>
  <path d="M604 252 C650 198 668 148 708 106 C736 76 774 74 788 108 C802 142 810 196 848 252"
        fill="none" stroke="{AMBER}" stroke-width="8" opacity=".06"/>
  <path d="M604 252 C650 198 668 148 708 106 C736 76 774 74 788 108 C802 142 810 196 848 252"
        fill="none" stroke="url(#cusp)" stroke-width="1.8"/>
  <g fill="{AMBER}">
    <circle cx="688" cy="82" r="1.4" opacity=".55"/><circle cx="810" cy="74" r="1.1" opacity=".4"/>
    <circle cx="832" cy="160" r="1.3" opacity=".45"/><circle cx="634" cy="130" r="1.1" opacity=".35"/>
  </g>
</g>
<text class="lbl" x="42" y="50" fill="{AMBER}">AI/ML · GPU COMPUTING · SIMULATION</text>
<text class="lbl" x="838" y="50" text-anchor="end" fill="{SUB}">OPEN TO SUMMER 2027 INTERNSHIPS</text>
<text class="title" x="40" y="148" font-size="66" fill="{TEXT}">Ankit Chetri<tspan fill="{AMBER}">.</tspan></text>
<text class="sans" x="44" y="188" font-size="17" font-weight="500" fill="{SUB}">CS undergraduate building AI/ML, GPU, and simulation systems.</text>
<line x1="42" y1="224" x2="838" y2="224" stroke="{HAIR}"/>
<text class="met" x="42" y="262" font-size="28" fill="{AMBER}">{oss:02d}</text>
<text class="lbl" x="42" y="284" fill="{MUTED}">MERGED UPSTREAM PRS</text>
<text class="met" x="330" y="262" font-size="28" fill="{TEXT}">02</text>
<text class="lbl" x="330" y="284" fill="{MUTED}">RESEARCH PREPRINTS</text>
<text class="met" x="618" y="262" font-size="28" fill="{TEXT}">{esc(prod)}</text>
<text class="lbl" x="618" y="284" fill="{MUTED}">PRODUCTION PRS</text>
"""
    aria = (
        "Ankit Chetri, CS undergraduate building AI/ML, GPU, and simulation systems. "
        f"{oss} merged upstream PRs, two research preprints, "
        f"and {prod} production PRs. Open to Summer 2027 internships."
    )
    return svg(W, h, aria, defs, art)


def render_oss():
    row_h = 100
    h = 24 + row_h * len(PRS)
    body = []
    for i, pr in enumerate(PRS):
        y = 12 + i * row_h
        if i:
            body.append(f'<line x1="40" y1="{y}" x2="840" y2="{y}" stroke="{HAIR}"/>')
        body.append(f'<text class="lbl" x="40" y="{y + 34}" fill="{AMBER}">{esc(pr["org"])}</text>')
        body.append(f'<text class="lbl" x="840" y="{y + 34}" text-anchor="end" fill="{MUTED}">{esc(pr["pr"])}</text>')
        body.append(
            f'<text class="met" x="40" y="{y + 76}" font-size="36" fill="{AMBER}">{esc(pr["metric"])}'
            f'<tspan dx="14" font-size="15.5" font-weight="600" letter-spacing="-.2px" fill="{TEXT}">'
            f'{esc(pr["metric_label"])}</tspan></text>'
        )
        body.append(
            f'<text class="note" x="840" y="{y + 76}" text-anchor="end" fill="{MUTED}">{esc(pr["note"])}</text>'
        )
    aria = "Merged upstream open-source pull requests: " + "; ".join(
        f'{pr["org"]} {pr["pr"]}, {pr["metric"]} {pr["metric_label"]} ({pr["note"]})' for pr in PRS
    )
    return svg(W, h, aria, "", "\n".join(body))


def render_work():
    h = 512
    body = []
    shomei, lumenfold, meantendo = PROJECTS

    # Featured: SHOMEI
    x, y, w, ch = 24, 24, 832, 236
    body.append(card(x, y, w, ch))
    body.append(f'<text class="lbl" x="48" y="56" fill="{AMBER}">{esc(shomei["label"])}</text>')
    body.append(f'<text class="title" x="48" y="96" font-size="24" fill="{TEXT}">{esc(shomei["title"])}</text>')
    body.append(f'<text class="note" x="48" y="120" fill="{MUTED}">{esc(shomei["stack"])}</text>')
    mx = 48
    for value, label in shomei["metrics"]:
        body.append(f'<text class="met" x="{mx}" y="162" font-size="26" fill="{AMBER}">{esc(value)}</text>')
        body.append(f'<text class="sans" x="{mx}" y="180" font-size="12.5" fill="{SUB}">{esc(label)}</text>')
        mx += 282
    body.append(f'<text class="sans" x="48" y="216" font-size="12.5" fill="{SUB}">{esc(shomei["note"])}</text>')

    # Result bars: on-time pose success, 2.9 ms budget
    cx0, cw = 608, 224
    body.append(f'<text class="note" x="{cx0}" y="56" fill="{MUTED}">SUCCESS WITHIN 2.9 MS</text>')
    peak = max(value for _, value, _ in shomei["chart"])
    for i, (name, value, hot) in enumerate(shomei["chart"]):
        ly = 90 + i * 38
        bar_w = cw * value / peak
        body.append(
            f'<text class="note" x="{cx0}" y="{ly}" fill="{TEXT if hot else SUB}">{esc(name)}</text>'
        )
        body.append(
            f'<text class="note" x="{cx0 + cw}" y="{ly}" text-anchor="end" fill="{AMBER if hot else MUTED}">'
            f'{value:.2f}%</text>'
        )
        body.append(
            f'<rect class="growx" x="{cx0}" y="{ly + 8}" width="{bar_w:.1f}" height="6" rx="3" '
            f'fill="{AMBER if hot else STEEL}" style="transform-origin:{cx0}px {ly + 11}px"/>'
        )

    # Supporting work: LUMENFOLD and Meantendo
    sw, sh, sy = 408, 212, 276
    for i, proj in enumerate((lumenfold, meantendo)):
        x = 24 + i * (sw + 16)
        body.append(card(x, sy, sw, sh))
        body.append(f'<text class="lbl" x="{x + 22}" y="{sy + 34}" fill="{AMBER}">{esc(proj["label"])}</text>')
        body.append(
            f'<text class="lbl" x="{x + sw - 22}" y="{sy + 34}" text-anchor="end" fill="{MUTED}">'
            f'{esc(proj["right"])}</text>'
        )
        for j, line in enumerate(proj["title"]):
            body.append(
                f'<text class="title" x="{x + 22}" y="{sy + 68 + j * 24}" font-size="21" fill="{TEXT}">'
                f'{esc(line)}</text>'
            )
        mx = x + 22
        for value, label in proj["metrics"]:
            body.append(f'<text class="met" x="{mx}" y="{sy + 128}" font-size="24" fill="{AMBER}">{esc(value)}</text>')
            body.append(f'<text class="sans" x="{mx}" y="{sy + 146}" font-size="11.5" fill="{SUB}">{esc(label)}</text>')
            mx += 182
        body.append(f'<text class="sans" x="{x + 22}" y="{sy + 184}" font-size="12" fill="{SUB}">{esc(proj["note"])}</text>')

    aria = (
        "Selected work. SHOMEI: low-overlap 3D point cloud registration; on 1,256 3DLoMatch pairs, "
        "pose success within 2.9 ms rises from 40.78% to 51.54% versus mutual RANSAC, with median CPU "
        "verification cut from 2.36 to 1.09 ms and 25 Lean 4 theorems. "
        "LUMENFOLD: first-author wave-corrected caustics over photon splatting, 0.917 correlation "
        "against an 810k-ray trace, 36 ms bakes versus 34 s SPPM on one scene. "
        "Meantendo: ESP32 handheld console with sub-2 ms ESP-NOW peer-to-peer multiplayer and 17 apps and games."
    )
    return svg(W, h, aria, "", "\n".join(body))


def render_all(stats, out_dir):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    files = {
        "hero.svg": render_hero(stats),
        "oss.svg": render_oss(),
        "work.svg": render_work(),
    }
    for name, content in files.items():
        (out / name).write_text(content, encoding="utf-8")
    return list(files)
