#!/usr/bin/env python3
"""Render the bespoke SVG graphics for the profile README.

Everything is plain stdlib Python + hand-built SVG, styled as an optical lab
notebook: ink panels, hairline registration marks, warm caustic amber, and
system sans/mono typography. Each card is a self-contained SVG document so
GitHub's image proxy serves it without external fonts or scripts.
"""
import math
from datetime import date
from pathlib import Path

from content import PRS, PROJECTS

W = 880

BG = "#080d10"
PANEL = "#0d161a"
BORDER = "#1d2c33"
HAIR = "#18272e"
TEXT = "#eef4ef"
SUB = "#a4b4ad"
MUTED = "#6f837c"
AMBER = "#f6b45a"
AMBER_HI = "#ffd6a1"

FONT_SANS = "ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, 'SF Mono', SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

LANG_COLORS = {
    "JavaScript": "#f1e05a",
    "HTML": "#e34c26",
    "C++": "#f34b7d",
    "Python": "#3572A5",
    "CSS": "#563d7c",
    "TypeScript": "#3178c6",
    "Java": "#b07219",
    "Rust": "#dea584",
    "Lean": "#a0a2d2",
    "C#": "#178600",
    "C": "#8b949e",
    "HLSL": "#aace60",
    "Other": "#6e7681",
}

BASE_CSS = f"""
  .sans {{ font-family: {FONT_SANS}; }}
  .mono {{ font-family: {FONT_MONO}; }}
  .lbl {{ font-family: {FONT_MONO}; font-size: 9.5px; letter-spacing: 1.35px; font-weight: 600; }}
  .lbl2 {{ font-family: {FONT_MONO}; font-size: 10.5px; letter-spacing: .9px; font-weight: 500; }}
  .met {{ font-family: {FONT_SANS}; font-weight: 800; letter-spacing: -1.6px; }}
  .title {{ font-family: {FONT_SANS}; font-weight: 800; letter-spacing: -1.1px; }}
  .body {{ font-family: {FONT_SANS}; font-size: 11.5px; }}
  .note {{ font-family: {FONT_MONO}; font-size: 9.5px; letter-spacing: .15px; }}
  .growx {{ animation: growx 1.1s cubic-bezier(.2,.8,.2,1) both; }}
  .growy {{ animation: growy 1.1s cubic-bezier(.2,.8,.2,1) both; }}
  .draw {{ animation: dash 7s linear infinite; }}
  .breathe {{ animation: breathe 6.5s ease-in-out infinite; }}
  @keyframes growx {{ from {{ transform: scaleX(0) }} to {{ transform: scaleX(1) }} }}
  @keyframes growy {{ from {{ transform: scaleY(0) }} to {{ transform: scaleY(1) }} }}
  @keyframes dash {{ to {{ stroke-dashoffset: -180 }} }}
  @keyframes breathe {{ 0%, 100% {{ opacity: .82 }} 50% {{ opacity: 1 }} }}
  @media (prefers-reduced-motion: reduce) {{
    * {{ animation: none !important; }}
  }}
"""


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def fmt_bytes(n):
    return f"{n / (1024 * 1024):.1f} MB"


def svg(w, h, aria, defs, body, extra_css=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(aria)}">
<title>{esc(aria)}</title>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#0d1a1e"/>
    <stop offset="1" stop-color="#070c0f"/>
  </linearGradient>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">
    <circle cx="1.5" cy="1.5" r="1" fill="#16262c"/>
  </pattern>
  <clipPath id="frame"><rect width="{w}" height="{h}" rx="20"/></clipPath>
  {defs}
</defs>
<style>{BASE_CSS}{extra_css}</style>
<rect width="{w}" height="{h}" rx="20" fill="url(#bg)"/>
<rect width="{w}" height="{h}" rx="20" fill="url(#dots)" opacity=".55"/>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="19.5" fill="none" stroke="{BORDER}"/>
{body}
</svg>
"""


def panel(x, y, w, h):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>'
        f'<path d="M{x + 1} {y + 15}V{y + 1}H{x + 15}" fill="none" stroke="{AMBER}" stroke-width="1.4" opacity=".55"/>'
        f'<path d="M{x + w - 15} {y + h - 1}H{x + w - 1}V{y + h - 15}" fill="none" stroke="{AMBER}" stroke-width="1.4" opacity=".3"/>'
    )


def head_right(x, y, big, small):
    return (
        f'<text class="met" x="{x}" y="{y}" text-anchor="end" font-size="46" fill="{AMBER}">{esc(big)}</text>'
        f'<text class="lbl" x="{x}" y="{y + 18}" text-anchor="end" fill="{MUTED}">{esc(small)}</text>'
    )


def render_hero(stats):
    h = 334
    contrib = stats["contributions"]["total"]
    stars = stats["repos"]["stars"]
    oss = stats.get("oss_merged", 5)
    prod = stats.get("production_prs", "21+")

    rays = []
    for i in range(13):
        tx = 548 + i * 28
        midx = (742 + tx) / 2 + 14
        amber = i in (2, 5, 8, 11)
        col = AMBER if amber else "#28414a"
        op = ".30" if amber else ".42"
        cls = ' class="draw"' if amber else ""
        rays.append(
            f'<path d="M742 84 Q {midx:.1f} 166 {tx} 240" fill="none" stroke="{col}" '
            f'stroke-width="{1.2 if amber else 1}" opacity="{op}"{cls}/>'
        )

    defs = f"""
  <radialGradient id="hglow" cx="50%" cy="50%" r="50%">
    <stop offset="0" stop-color="{AMBER}" stop-opacity=".30"/>
    <stop offset=".55" stop-color="{AMBER}" stop-opacity=".08"/>
    <stop offset="1" stop-color="{AMBER}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="cusp" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{AMBER}" stop-opacity=".15"/>
    <stop offset=".5" stop-color="{AMBER_HI}"/>
    <stop offset="1" stop-color="{AMBER}" stop-opacity=".2"/>
  </linearGradient>
"""
    art = f"""
<g clip-path="url(#frame)">
  <circle cx="742" cy="92" r="170" fill="url(#hglow)"/>
  {''.join(rays)}
  <g transform="rotate(-22 742 92)">
    <ellipse cx="742" cy="92" rx="152" ry="54" fill="none" stroke="#22363d" stroke-width="1"/>
    <ellipse cx="742" cy="92" rx="114" ry="38" fill="none" stroke="#1b2b31" stroke-width="1"/>
    <ellipse cx="742" cy="92" rx="132" ry="46" fill="none" stroke="{AMBER}" stroke-width="1" opacity=".38" stroke-dasharray="4 10" class="draw"/>
  </g>
  <path d="M604 242 C648 190 666 138 706 94 C734 62 772 58 786 92 C800 126 806 182 840 242"
        fill="none" stroke="{AMBER}" stroke-width="9" opacity=".07"/>
  <path d="M604 242 C648 190 666 138 706 94 C734 62 772 58 786 92 C800 126 806 182 840 242"
        fill="none" stroke="url(#cusp)" stroke-width="1.9"/>
  <path d="M566 242 C628 202 652 150 700 102 C734 68 776 70 792 106 C808 142 820 196 852 242"
        fill="none" stroke="{AMBER}" stroke-width="1" opacity=".28" stroke-dasharray="2 7"/>
  <g fill="{AMBER}">
    <circle cx="684" cy="70" r="1.4" opacity=".7"/><circle cx="806" cy="62" r="1.1" opacity=".5"/>
    <circle cx="828" cy="150" r="1.3" opacity=".55"/><circle cx="630" cy="118" r="1.1" opacity=".45"/>
    <circle cx="764" cy="42" r="1" opacity=".5"/><circle cx="862" cy="196" r="1.2" opacity=".4"/>
  </g>
  <g fill="#7fa3ad" opacity=".35">
    <circle cx="606" cy="52" r="1"/><circle cx="864" cy="96" r="1"/>
    <circle cx="672" cy="146" r="1"/><circle cx="880" cy="222" r="1"/>
  </g>
</g>
<text class="lbl" x="44" y="52" fill="{MUTED}">JAIPUR, INDIA · 26.9°N 75.8°E</text>
<text class="lbl" x="836" y="52" text-anchor="end" fill="{AMBER}">OPEN TO RESEARCH &amp; INTERNSHIPS</text>
<text class="title" x="42" y="140" font-size="60" fill="{TEXT}">Ankit Chetri<tspan fill="{AMBER}">.</tspan></text>
<text class="sans" x="44" y="176" font-size="16.5" font-weight="600" fill="{SUB}">Cat-coded builder turning ideas into working systems.</text>
<text class="sans" x="44" y="201" font-size="13" fill="{MUTED}">Open-source kernels, GPU graphics, and ESP32 hardware.</text>
<line x1="42" y1="236" x2="838" y2="236" stroke="{HAIR}"/>
<line x1="228" y1="254" x2="228" y2="308" stroke="{HAIR}"/>
<line x1="428" y1="254" x2="428" y2="308" stroke="{HAIR}"/>
<line x1="628" y1="254" x2="628" y2="308" stroke="{HAIR}"/>
<text class="met" x="42" y="286" font-size="25" fill="{AMBER}">{oss:02d}</text>
<text class="lbl" x="42" y="303" fill="{MUTED}">MERGED OSS PRS</text>
<text class="met" x="248" y="286" font-size="25" fill="{TEXT}">{esc(prod)}</text>
<text class="lbl" x="248" y="303" fill="{MUTED}">PRODUCTION PRS</text>
<text class="met" x="448" y="286" font-size="25" fill="{TEXT}">{contrib}</text>
<text class="lbl" x="448" y="303" fill="{MUTED}">CONTRIBUTIONS / YR</text>
<text class="met" x="648" y="286" font-size="25" fill="{TEXT}">{stars}</text>
<text class="lbl" x="648" y="303" fill="{MUTED}">GITHUB STARS</text>
"""
    return svg(
        W, h,
        "Ankit Chetri - cat-coded builder turning ideas into working systems. Open to research apprenticeships and internships.",
        defs, art,
    )


def render_oss(stats):
    y1, hh = 132, 198
    y2 = y1 + hh + 16
    y3 = y2 + hh + 16
    h = y3 + hh + 24
    defs = ""
    body = []
    body.append(f'<text class="lbl" x="24" y="42" fill="{AMBER}">FIG. 01 — UPSTREAM / OPEN SOURCE</text>')
    body.append(f'<text class="title" x="24" y="86" font-size="35" fill="{TEXT}">Five merges, five codebases.</text>')
    body.append(
        f'<text class="sans" x="24" y="110" font-size="13" fill="{SUB}">'
        f'Each reviewed, measured, and merged by the team that owns the code · December 2026.</text>'
    )
    body.append(head_right(856, 82, f"{len(PRS):02d}", "MERGED PRs"))

    wide, narrow, gap = 504, 312, 16
    positions = {
        "warp": (24, y1, wide, hh),
        "mujoco": (24 + wide + gap, y1, narrow, hh),
        "polychrom": (24, y2, narrow, hh),
        "g3d": (24 + narrow + gap, y2, wide, hh),
        "nemoclaw": (24, y3, W - 48, hh),
    }

    for pr in PRS:
        x, y, w, ch = positions[pr["key"]]
        body.append(panel(x, y, w, ch))
        # top labels
        body.append(f'<text class="lbl" x="{x + 22}" y="{y + 27}" fill="{AMBER}">{esc(pr["org"])}</text>')
        body.append(
            f'<text class="lbl" x="{x + w - 22}" y="{y + 27}" text-anchor="end" fill="{MUTED}">{esc(pr["pr"])}</text>'
        )
        body.append(
            f'<text class="met" x="{x + 22}" y="{y + 88}" font-size="42" fill="{TEXT}">'
            f'{esc(pr["metric"])}</text>'
        )
        body.append(
            f'<text class="sans" x="{x + 22}" y="{y + 110}" font-size="13.5" font-weight="600" fill="{SUB}">'
            f'{esc(pr["metric_label"])}</text>'
        )
        # body lines
        lx = x + 22
        for i, line in enumerate(pr["lines"]):
            body.append(
                f'<text class="sans" x="{lx}" y="{y + 137 + i * 16}" font-size="11" fill="{SUB}">{esc(line)}</text>'
            )
        body.append(
            f'<text class="note" x="{lx}" y="{y + 177}" fill="{MUTED}">{esc(pr["foot"])}</text>'
        )

    # --- bespoke mini visuals -------------------------------------------------
    # warp: dense vs sum-factorized bars
    x, y, w, _ = positions["warp"]
    vx, vy = x + w - 178, y + 48
    body.append(f'<text class="lbl" x="{vx}" y="{vy}" fill="{MUTED}">OPS / ELEMENT</text>')
    body.append(f'<text class="note" x="{vx}" y="{vy + 25}" fill="{SUB}">DENSE P³Q³ · 729</text>')
    body.append(f'<rect x="{vx}" y="{vy + 31}" width="132" height="8" rx="4" fill="#1b2c33"/>')
    body.append(f'<text class="note" x="{vx}" y="{vy + 61}" fill="{AMBER}">TENSOR · 243</text>')
    body.append(
        f'<rect class="growx" x="{vx}" y="{vy + 67}" width="44" height="8" rx="4" fill="{AMBER}" '
        f'style="transform-origin:{vx}px {vy + 75}px;animation-delay:.15s"/>'
    )
    body.append(f'<text class="note" x="{vx}" y="{vy + 96}" fill="{MUTED}">3× fewer — same contraction</text>')

    # mujoco: 25k -> 46k vertical bars
    x, y, w, _ = positions["mujoco"]
    base_y = y + 107
    body.append(f'<rect x="{x + w - 84}" y="{base_y - 28}" width="16" height="28" rx="3" fill="#2c454f"/>')
    body.append(
        f'<rect class="growy" x="{x + w - 58}" y="{base_y - 53}" width="16" height="53" rx="3" fill="{AMBER}" '
        f'style="transform-origin:{x + w - 50}px {base_y}px;animation-delay:.2s"/>'
    )
    body.append(f'<text class="note" x="{x + w - 76}" y="{base_y + 15}" text-anchor="middle" fill="{MUTED}">25k</text>')
    body.append(f'<text class="note" x="{x + w - 50}" y="{base_y + 15}" text-anchor="middle" fill="{AMBER}">46k</text>')

    # polychrom: linked loops motif
    x, y, w, _ = positions["polychrom"]
    cx, cy = x + w - 72, y + 66
    body.append(f'<circle cx="{cx - 12}" cy="{cy}" r="18" fill="none" stroke="{AMBER}" stroke-width="1.8" opacity=".85"/>')
    body.append(f'<circle cx="{cx + 12}" cy="{cy + 11}" r="18" fill="none" stroke="#36525c" stroke-width="1.8"/>')
    body.append(f'<circle cx="{cx - 12}" cy="{cy}" r="24" fill="none" stroke="{AMBER}" stroke-width="1" opacity=".3" stroke-dasharray="2 6" class="draw"/>')
    for dx, dy in [(-25, -14), (25, -4), (2, 33)]:
        body.append(f'<circle cx="{cx + dx}" cy="{cy + dy}" r="2" fill="{AMBER}" opacity=".75"/>')

    # 3dgrut: flipped frame -> upright frame
    x, y, w, _ = positions["g3d"]
    fx, fy = x + w - 174, y + 84
    # flipped (-Y down)
    body.append(f'<line x1="{fx}" y1="{fy}" x2="{fx}" y2="{fy + 34}" stroke="#38525c" stroke-width="1.6"/>')
    body.append(f'<line x1="{fx}" y1="{fy}" x2="{fx + 28}" y2="{fy}" stroke="#38525c" stroke-width="1.6"/>')
    body.append(f'<text class="note" x="{fx + 6}" y="{fy + 47}" fill="{MUTED}">−Y</text>')
    # arrow
    body.append(
        f'<path d="M{fx + 42} {fy + 18} Q {fx + 66} {fy - 8} {fx + 92} {fy + 6}" fill="none" '
        f'stroke="{AMBER}" stroke-width="1.5" class="draw"/>'
    )
    body.append(f'<path d="M{fx + 88} {fy + 2} L {fx + 94} {fy + 7} L {fx + 87} {fy + 10}" fill="none" stroke="{AMBER}" stroke-width="1.5"/>')
    # upright (+Y up)
    ux, uy = x + w - 64, y + 88
    body.append(f'<line x1="{ux}" y1="{uy + 26}" x2="{ux}" y2="{uy - 10}" stroke="{AMBER}" stroke-width="1.8"/>')
    body.append(f'<line x1="{ux}" y1="{uy + 26}" x2="{ux + 26}" y2="{uy + 26}" stroke="#5f7f89" stroke-width="1.6"/>')
    body.append(f'<path d="M{ux - 4} {uy - 5} L {ux} {uy - 11} L {ux + 4} {uy - 5}" fill="none" stroke="{AMBER}" stroke-width="1.6"/>')
    body.append(f'<text class="note" x="{ux - 4}" y="{uy - 18}" fill="{AMBER}">+Y</text>')

    # nemoclaw: sorted-set range lookup over a prefix interval
    x, y, w, _ = positions["nemoclaw"]
    nx, ny = x + w - 264, y + 54
    body.append(f'<text class="lbl" x="{nx}" y="{ny}" fill="{MUTED}">SORTED SET · range(name + "/")</text>')
    for i in range(9):
        bx = nx + i * 24
        hit = i in (3, 4, 5)
        col = AMBER if hit else "#243840"
        op = ".9" if hit else ".8"
        body.append(f'<rect x="{bx}" y="{ny + 16}" width="16" height="34" rx="3" fill="{col}" opacity="{op}"/>')
    body.append(f'<path d="M{nx + 72} {ny + 12} H{nx + 136}" stroke="{AMBER}" stroke-width="1.6"/>')
    body.append(
        f'<path d="M{nx + 72} {ny + 7} V{ny + 17} M{nx + 136} {ny + 7} V{ny + 17}" '
        f'stroke="{AMBER}" stroke-width="1.6"/>'
    )
    body.append(f'<text class="note" x="{nx}" y="{ny + 70}" fill="{SUB}">first ≥ prefix decides in O(log n)</text>')

    return svg(
        W, h,
        "Open source contributions: five merged PRs in NVIDIA Warp, MuJoCo Warp, polychrom, 3DGRUT, and NemoClaw",
        defs, "\n".join(body),
    )


def airy_bars(cx, cy, width=246, n=61, height=78):
    out = []
    for i in range(n):
        t = (i - (n - 1) / 2) / ((n - 1) / 2)
        env = math.exp(-2.6 * abs(t))
        fringe = 0.42 * abs(math.sin(8.4 * t)) * math.exp(-1.8 * abs(t))
        amp = min(1.0, env + fringe)
        bh = 7 + height * amp
        x = cx + (i - (n - 1) / 2) * (width / n)
        op = 0.16 + 0.78 * amp
        col = AMBER if amp > 0.42 else "#8d6a35"
        out.append(
            f'<line x1="{x:.1f}" y1="{cy - bh / 2:.1f}" x2="{x:.1f}" y2="{cy + bh / 2:.1f}" '
            f'stroke="{col}" stroke-width="2.1" stroke-linecap="round" opacity="{op:.2f}"/>'
        )
    return "".join(out)


def render_work(stats):
    h = 550
    body = []
    body.append(f'<text class="lbl" x="24" y="42" fill="{AMBER}">FIG. 02 — SELECTED WORK</text>')
    body.append(f'<text class="title" x="24" y="86" font-size="34" fill="{TEXT}">Made from scratch, measured in public.</text>')
    body.append(head_right(856, 82, f"{len(PROJECTS):02d}", "PROJECTS"))

    # LUMENFOLD wide card
    y, lh, w = 128, 190, 832
    body.append(panel(24, y, w, lh))
    proj = PROJECTS[0]
    body.append(f'<text class="lbl" x="48" y="{y + 27}" fill="{AMBER}">{esc(proj["label"])}</text>')
    body.append(f'<text class="lbl" x="{856 - 24}" y="{y + 27}" text-anchor="end" fill="{MUTED}">{esc(proj["right"])}</text>')
    body.append(f'<text class="title" x="48" y="{y + 61}" font-size="21" fill="{TEXT}">{esc(proj["title"])}</text>')
    mx = 48
    for value, label in proj["metrics"]:
        body.append(f'<text class="met" x="{mx}" y="{y + 94}" font-size="19" fill="{AMBER}">{esc(value)}</text>')
        body.append(f'<text class="sans" x="{mx}" y="{y + 111}" font-size="10.5" fill="{SUB}">{esc(label)}</text>')
        mx += {"0.917": 170, "99.9%": 168, "36 ms": 160}[value]
    for i, line in enumerate(proj["lines"]):
        body.append(f'<text class="sans" x="48" y="{y + 139 + i * 16}" font-size="11" fill="{SUB}">{esc(line)}</text>')
    # airy visual on the right
    body.append(f'<rect x="{24 + w - 314}" y="{y + 28}" width="282" height="134" rx="8" fill="#0a1216" stroke="{HAIR}"/>')
    body.append(f'<g class="breathe">{airy_bars(24 + w - 173, y + 92, 252, 59, 80)}</g>')
    body.append(f'<text class="lbl" x="{24 + w - 299}" y="{y + 150}" fill="{MUTED}">AIRY FOLD BAND</text>')
    body.append(f'<text class="note" x="{24 + w - 44}" y="{y + 150}" text-anchor="end" fill="{AMBER}">r = 0.917</text>')

    # three small cards
    y2, ch = 334, 192
    cw, cgap = 268, 14
    xs = {"meantendo": 24, "raytracing": 24 + cw + cgap, "shadowintern": 24 + 2 * (cw + cgap)}
    for proj in PROJECTS[1:]:
        key = proj["key"]
        x = xs[key]
        body.append(panel(x, y2, cw, ch))
        body.append(f'<text class="lbl" x="{x + 20}" y="{y2 + 25}" fill="{AMBER}">{esc(proj["label"])}</text>')
        body.append(f'<text class="lbl" x="{x + cw - 20}" y="{y2 + 25}" text-anchor="end" fill="{MUTED}">{esc(proj["right"])}</text>')
        for i, line in enumerate(proj["title"]):
            body.append(f'<text class="title" x="{x + 20}" y="{y2 + 55 + i * 21}" font-size="16.5" fill="{TEXT}">{esc(line)}</text>')
        for i, line in enumerate(proj["lines"]):
            body.append(f'<text class="sans" x="{x + 20}" y="{y2 + 104 + i * 16}" font-size="10.5" fill="{SUB}">{esc(line)}</text>')

    # meantendo visual: two nodes + ESP-NOW arcs
    x, y = xs["meantendo"], y2
    cy = y + 152
    for nxc in (x + 54, x + cw - 54):
        body.append(f'<rect x="{nxc - 15}" y="{cy - 9}" width="30" height="18" rx="4" fill="#132128" stroke="#314b55"/>')
        body.append(f'<line x1="{nxc}" y1="{cy - 9}" x2="{nxc}" y2="{cy - 17}" stroke="#4c6b76" stroke-width="1.2"/>')
        body.append(f'<circle cx="{nxc}" cy="{cy}" r="2" fill="{AMBER}"/>')
    for i, curve in enumerate([-8, -17, -26]):
        body.append(
            f'<path d="M{x + 79} {cy} Q {x + cw / 2} {cy + curve * 1.5} {x + cw - 79} {cy}" fill="none" '
            f'stroke="{AMBER}" stroke-width="1.2" opacity="{0.8 - i * 0.22:.2f}" stroke-dasharray="3 6" class="draw"/>'
        )
    body.append(f'<text class="note" x="{x + cw / 2}" y="{y + 180}" text-anchor="middle" fill="{MUTED}">ESP-NOW · BLE · OTA</text>')

    # raytracing visual: rays bouncing off a sphere
    x, y = xs["raytracing"], y2
    cy = y + 150
    scx, scy, sr = x + cw - 84, cy, 16
    defs_sphere = (
        f'<radialGradient id="sphere" cx="35%" cy="30%" r="75%">'
        f'<stop offset="0" stop-color="{AMBER_HI}"/><stop offset=".5" stop-color="{AMBER}"/>'
        f'<stop offset="1" stop-color="#3b2b1c"/></radialGradient>'
    )
    body.append(f'<defs>{defs_sphere}</defs>')
    body.append(f'<circle cx="{scx}" cy="{scy}" r="{sr}" fill="url(#sphere)" opacity=".95"/>')
    body.append(f'<circle cx="{scx}" cy="{scy}" r="{sr + 6}" fill="none" stroke="{AMBER}" stroke-width="1" opacity=".22"/>')
    rays = [
        (x + 28, cy - 16, scx - 8, scy - 10, x + cw - 28, cy - 26),
        (x + 28, cy + 2, scx - 15, scy + 5, x + cw - 28, cy + 2),
        (x + 28, cy + 18, scx - 4, scy + 15, x + cw - 28, cy + 26),
    ]
    for x0, y0, hx, hy, x2, y2r in rays:
        body.append(
            f'<path d="M{x0} {y0} L {hx} {hy} L {x2} {y2r}" fill="none" stroke="#5e818c" stroke-width="1" opacity=".75"/>'
        )
        body.append(f'<circle cx="{hx}" cy="{hy}" r="1.8" fill="{AMBER}"/>')
    body.append(f'<text class="note" x="{x + 20}" y="{y + 180}" fill="{MUTED}">UNITY · HLSL · COMPUTE</text>')

    # shadowintern visual: ascending XP bars
    x, y = xs["shadowintern"], y2
    base_y = y + 166
    for i in range(12):
        bh = 5 + i * 1.9
        bx = x + 54 + i * 13.5
        body.append(
            f'<rect x="{bx:.1f}" y="{base_y - bh:.1f}" width="8" height="{bh:.1f}" rx="2" '
            f'fill="{AMBER}" opacity="{0.25 + i * 0.06:.2f}"/>'
        )
    body.append(f'<text class="note" x="{x + 20}" y="{y + 180}" fill="{MUTED}">REACT · THREE.JS · ZUSTAND</text>')

    return svg(
        W, h,
        "Selected work: LUMENFOLD wave-corrected caustics, Meantendo ESP32 console, Unity raytracing lab, and ShadowIntern game",
        "", "\n".join(body),
    )


def render_range(stats):
    h = 352
    bands = stats["repos"]["bytes"]
    langs = stats["languages"]
    named = langs[:6]
    rest = sum(b for _, b in langs[6:])
    slices = [(name, n, LANG_COLORS.get(name, MUTED)) for name, n in named]
    if rest:
        slices.append(("Other", rest, LANG_COLORS["Other"]))
    repos = stats["repos"]["source"]

    body = []
    body.append(f'<text class="lbl" x="24" y="44" fill="{AMBER}">FIG. 03 — RANGE / PUBLIC CODE FOOTPRINT</text>')
    body.append(f'<text class="title" x="24" y="90" font-size="33" fill="{TEXT}">What I write here.</text>')
    body.append(
        f'<text class="sans" x="24" y="118" font-size="13" fill="{SUB}">'
        f'Bytes across {repos} public source repositories, live from the GitHub API.</text>'
    )
    body.append(
        f'<text class="lbl" x="856" y="44" text-anchor="end" fill="{MUTED}">'
        f'UPDATED {esc(stats.get("updated", ""))}</text>'
    )

    cx, cy, r, sw = 132, 226, 64, 22
    circ = 2 * math.pi * r
    gap = 2.6
    body.append(f'<circle cx="{cx}" cy="{cy}" r="{r + 16}" fill="none" stroke="{HAIR}"/>')
    body.append(
        f'<circle cx="{cx}" cy="{cy}" r="{r + 16}" fill="none" stroke="{AMBER}" stroke-width="1" '
        f'opacity=".26" stroke-dasharray="2 9" class="draw"/>'
    )
    offset = 0.0
    for name, nbytes, color in slices:
        frac = nbytes / bands
        seg = circ * frac
        draw = max(seg - gap, 1.0)
        body.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-dasharray="{draw:.2f} {circ - draw:.2f}" '
            f'stroke-dashoffset="{-offset:.2f}" transform="rotate(-90 {cx} {cy})"/>'
        )
        offset += seg
    body.append(f'<circle cx="{cx}" cy="{cy}" r="{r - sw / 2 - 4}" fill="{PANEL}"/>')
    body.append(f'<text class="met" x="{cx}" y="{cy + 3}" text-anchor="middle" font-size="25" fill="{TEXT}">{fmt_bytes(bands).split()[0]}</text>')
    body.append(f'<text class="lbl" x="{cx}" y="{cy + 19}" text-anchor="middle" fill="{MUTED}">MB · {repos} REPOS</text>')

    lx = [276, 572]
    ly = [168, 212, 256, 300]
    for i, (name, nbytes, color) in enumerate(slices):
        col, row = i // 4, i % 4
        x = lx[col]
        y = ly[row]
        pct = 100.0 * nbytes / bands
        body.append(f'<circle cx="{x + 5}" cy="{y - 5}" r="5" fill="{color}"/>')
        body.append(f'<text class="sans" x="{x + 20}" y="{y}" font-size="14.5" font-weight="600" fill="{TEXT}">{esc(name)}</text>')
        body.append(f'<text class="note" x="{x + 204}" y="{y}" text-anchor="end" fill="{SUB}" style="font-size:11px">{pct:.1f}%</text>')
        body.append(f'<text class="note" x="{x + 274}" y="{y}" text-anchor="end" fill="{MUTED}" style="font-size:10.5px">{fmt_bytes(nbytes)}</text>')

    body.append(
        f'<text class="note" x="24" y="334" fill="{MUTED}">'
        f'GitHub languages API · non-fork source repositories · bytes, not upstream work.</text>'
    )
    return svg(
        W, h,
        f"Language distribution across {repos} public source repositories: "
        + ", ".join(f"{name} {100 * n / bands:.1f}%" for name, n, _ in slices),
        "", "\n".join(body),
    )


def render_pulse(stats):
    h = 244
    days = stats["contributions"]["days"]
    total = stats["contributions"]["total"]
    parsed = sorted((date.fromisoformat(d), lvl) for d, lvl in days)
    start = parsed[0][0]
    first_row = (start.weekday() + 1) % 7  # Sunday = 0
    cells = []
    for d, lvl in parsed:
        row = (d.weekday() + 1) % 7
        col = ((d - start).days + first_row) // 7
        cells.append((d, col, row, lvl))

    body = []
    body.append(f'<text class="lbl" x="24" y="40" fill="{AMBER}">FIG. 04 — GITHUB PULSE / LIVE</text>')
    body.append(f'<text class="title" x="24" y="80" font-size="29" fill="{TEXT}">{total} contributions in the last year.</text>')
    body.append(
        f'<text class="lbl" x="856" y="40" text-anchor="end" fill="{MUTED}">UPDATED {esc(stats.get("updated", ""))}</text>'
    )

    # left stat blocks (2x2)
    stat_items = [
        (stats["profile"]["followers"], "FOLLOWERS"),
        (stats["repos"]["stars"], "STARS"),
        (stats["repos"]["source"], "SOURCE REPOS"),
        (stats.get("oss_merged", 5), "OSS PRs"),
    ]
    for i, (val, label) in enumerate(stat_items):
        x = 24 + (i % 2) * 78
        y = 148 + (i // 2) * 48
        body.append(f'<text class="met" x="{x}" y="{y}" font-size="21" fill="{AMBER if i == 3 else TEXT}">{val}</text>')
        body.append(f'<text class="lbl" x="{x}" y="{y + 13}" fill="{MUTED}" style="font-size:8.2px;letter-spacing:.9px">{label}</text>')

    # heatmap
    x0, y0, step, cell = 184, 128, 12.2, 9.2
    colors = ["#111c21", "#3d3123", "#7a552c", "#c78c45", "#f6b45a"]
    max_col = max(c for _, c, _, _ in cells)
    body.append('<g>')
    for d, col, row, lvl in cells:
        body.append(
            f'<rect x="{x0 + col * step:.1f}" y="{y0 + row * step:.1f}" width="{cell}" height="{cell}" '
            f'rx="2.2" fill="{colors[lvl]}"/>'
        )
    body.append('</g>')

    # month labels (skip if crowded)
    seen_months = set()
    last_x = -999
    for d, col, row, _ in cells:
        if d.day == 1 or (d == start):
            key = (d.year, d.month)
            if key in seen_months:
                continue
            seen_months.add(key)
            x = x0 + col * step
            if x - last_x >= 20:
                body.append(f'<text class="note" x="{x:.1f}" y="{y0 - 8}" fill="{MUTED}" style="font-size:8.5px">{d.strftime("%b").upper()}</text>')
                last_x = x

    body.append(
        f'<text class="note" x="24" y="230" fill="{MUTED}">'
        f'{len(cells)} days · {max_col + 1}-level calendar · refreshed daily via GitHub Actions</text>'
    )
    body.append(
        f'<text class="note" x="856" y="230" text-anchor="end" fill="{MUTED}">api/pulse.svg</text>'
    )
    return svg(
        W, h,
        f"GitHub pulse: {total} contributions in the last year, {stats['profile']['followers']} followers, {stats['repos']['stars']} stars",
        "", "\n".join(body),
    )


def render_all(stats, out_dir):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    files = {
        "hero.svg": render_hero(stats),
        "oss.svg": render_oss(stats),
        "work.svg": render_work(stats),
        "range.svg": render_range(stats),
        "pulse.svg": render_pulse(stats),
    }
    for name, content in files.items():
        (out / name).write_text(content, encoding="utf-8")
    return list(files)
