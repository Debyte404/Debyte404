#!/usr/bin/env python3
"""Render the animated ticker cards for the profile README.

Each card cycles one entry at a time: 4 merged upstream PRs and 4 selected
projects. The slides are plain CSS keyframes on opacity plus a small translate,
which GitHub serves through its image proxy intact - no SMIL, no scripts, no
web fonts.

    python gen.py
"""
import sys

W, H = 840, 264
DUR = 3.2                      # seconds per slide
PAD = 26                       # left gutter
ADV = 0.6                      # monospace advance estimate, fraction of font-size


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def overflows(text, size):
    return PAD + len(text) * size * ADV > W - 16


def card(out, aria, prompt, header_right, footer, slides):
    n = len(slides)
    total = n * DUR
    seg = 100.0 / n
    fin, fout = seg * 0.035, seg * 0.965
    tick_w = (W - 2 * PAD - (n - 1) * 8) / n

    bad = []
    for name, tag, head, meta, _ in slides:
        if overflows(f"{name}  {tag}", 18):
            bad.append(f"  repo overflows ({len(name) + len(tag)} chars): {name} {tag}")
        if overflows(head, 25):
            bad.append(f"  headline overflows ({len(head)} chars): {head}")
        if overflows(meta, 14.5):
            bad.append(f"  meta overflows ({len(meta)} chars): {meta}")
    if bad:
        print(f"{out}: FAIL", *bad, sep="\n")
        return False

    p = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}">',
        f"<title>{esc(aria)}</title>",
        "<defs>",
        '  <radialGradient id="bg" cx="14%" cy="0%" r="90%">',
        '    <stop offset="0" stop-color="#161f2c"/>',
        '    <stop offset="1" stop-color="#0d1117"/>',
        "  </radialGradient>",
        "</defs>",
        "<style>",
        '  .m { font-family: ui-monospace, "SF Mono", SFMono-Regular, Menlo, Consolas,'
        ' "Liberation Mono", monospace }',
        "  .prompt { fill: #7d8590; font-size: 14px }",
        "  .hright { fill: #58a6ff; font-size: 13px; font-weight: 600 }",
        "  .repo { fill: #58a6ff; font-size: 18px; font-weight: 600 }",
        "  .tag { fill: #7d8590; font-size: 15px; font-weight: 400 }",
        "  .head { fill: #e6edf3; font-size: 25px; font-weight: 700 }",
        "  .meta { fill: #8b949e; font-size: 14.5px }",
        f"  .slide {{ opacity: 0; animation: cyc {total}s linear infinite }}",
        "  .tick { fill: #21262d }",
        f"  .tick-on {{ fill: #58a6ff; opacity: 0; animation: cyc {total}s linear infinite }}",
        "  .cursor { fill: #3fb950; animation: blink 1.1s steps(1) infinite }",
        "  @keyframes cyc {",
        "    0%          { opacity: 0; transform: translateY(7px) }",
        f"    {fin:.4f}%  {{ opacity: 1; transform: translateY(0) }}",
        f"    {fout:.4f}% {{ opacity: 1; transform: translateY(0) }}",
        f"    {seg:.4f}%  {{ opacity: 0; transform: translateY(-7px) }}",
        "    100%        { opacity: 0; transform: translateY(-7px) }",
        "  }",
        "  @keyframes blink { 0%,50% { opacity: 1 } 50.01%,100% { opacity: 0 } }",
        "  @media (prefers-reduced-motion: reduce) {",
        "    .slide { animation: none; opacity: 0 }",
        "    .slide.first { opacity: 1 }",
        "    .tick-on { animation: none; opacity: 0 }",
        "    .tick-on.first { opacity: 1 }",
        "    .cursor { animation: none }",
        "  }",
        "</style>",
        f'<rect width="{W}" height="{H}" rx="12" fill="url(#bg)"/>',
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="11.5" fill="none" stroke="#30363d"/>',
        '<circle cx="24" cy="24" r="5" fill="#ff5f57"/>'
        '<circle cx="42" cy="24" r="5" fill="#febc2e"/>'
        '<circle cx="60" cy="24" r="5" fill="#28c840"/>',
        f'<text class="m prompt" x="84" y="29">{esc(prompt)}</text>',
        f'<text class="m hright" x="{W - 18}" y="29" text-anchor="end">{esc(header_right)}</text>',
        f'<line x1="16" y1="48" x2="{W - 16}" y2="48" stroke="#21262d"/>',
    ]

    for i, (name, tag, head, meta, dot) in enumerate(slides):
        cls = "slide first" if i == 0 else "slide"
        fb = ";opacity:1" if i == 0 else ""
        p += [
            f'<g class="{cls}" style="animation-delay:{-i * DUR:.3f}s{fb}">',
            f'  <circle cx="{PAD}" cy="86" r="9" fill="{dot}" opacity=".16"/>',
            f'  <circle cx="{PAD}" cy="86" r="4.5" fill="{dot}"/>',
            f'  <text class="m repo" x="{PAD + 18}" y="92">{esc(name)}'
            f'<tspan class="tag" dx="10">{esc(tag)}</tspan></text>',
            f'  <text class="m head" x="{PAD}" y="146">{esc(head)}</text>',
            f'  <text class="m meta" x="{PAD}" y="180">{esc(meta)}</text>',
            "</g>",
        ]

    for i in range(n):
        x = PAD + i * (tick_w + 8)
        cls = "tick-on first" if i == 0 else "tick-on"
        fb = ";opacity:1" if i == 0 else ""
        p.append(f'<rect class="tick" x="{x:.1f}" y="222" width="{tick_w:.1f}" height="4" rx="2"/>')
        p.append(
            f'<rect class="{cls}" x="{x:.1f}" y="222" width="{tick_w:.1f}" height="4" rx="2" '
            f'style="animation-delay:{-i * DUR:.3f}s{fb}"/>'
        )

    p += [
        f'<rect class="cursor" x="{PAD}" y="244" width="8" height="4" rx="2"/>',
        f'<text class="m meta" x="{W - 16}" y="250" text-anchor="end">{esc(footer)}</text>',
        "</svg>",
    ]
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(p) + "\n")
    print(f"{out}: {n} slides, {total:.1f}s loop, {H}px tall")
    return True


COMMITS = [
    ("NVIDIA/warp", "#2539", "1.35-1.74x faster FEM assembly",
     "Python, CUDA - sum-factorized Lagrange contractions, fallback, 8 Lean 4 theorems", "#3572A5"),
    ("google-deepmind/mujoco_warp", "#2121", "1.82x faster zero-damping Euler",
     "Python, Warp - device-side check, CUDA-graph branch, 25,329 to 46,086 steps/s", "#3572A5"),
    ("open2c/polychrom", "#88", "2.0-3.1x faster topology simplify",
     "C++ - spatial grids replace quadratic scans, 11 Lean 4 theorems, 6,398x linking", "#f34b7d"),
    ("nv-tlabs/3dgrut", "#281", "Upside-down USD export fixed",
     "Python, NumPy - O(1)-conditioned rewrite, 12 CI-wired tests, 8 Lean 4 theorems", "#3572A5"),
]

SYSTEMS = [
    ("LUMENFOLD", "research", "Wave-corrected caustics over photon splatting",
     "C++17, Python, CMake - 0.917 correlation vs 810k-ray trace, 26-page paper", "#3572A5"),
    ("Meantendo", "hardware", "ESP32 handheld, BLE pad, ESP-NOW mesh",
     "ESP32, C++ - 17 apps, sub-2ms P2P, snapback filter, OTA, zero-buffer raster", "#f34b7d"),
    ("Raytracing", "graphics", "GPU raytracer in Unity compute shaders",
     "Unity, C#, HLSL - per-pixel dispatch, analytic ray-sphere hits, packed buffers", "#178600"),
    ("ShadowIntern", "game", "Hackathon-winning work simulation",
     "React, Three.js, Zustand - Win98 workstation, XP, achievements, procedural audio", "#f1e05a"),
]

if __name__ == "__main__":
    ok = card(
        "commits.svg",
        "Four open-source contributions merged in December 2026: NVIDIA Warp, MuJoCo Warp, polychrom, and 3DGRUT",
        "upstream $ git log --author=Debyte404 --merged --since=2026-12-01",
        "4 merged",
        "4 merged - NVIDIA, DeepMind, open2c, NVIDIA SIL",
        COMMITS,
    )
    ok &= card(
        "systems.svg",
        "Selected work: LUMENFOLD, Meantendo, Raytracing, and ShadowIntern",
        "lab $ ls -1 selected/ --explain",
        "4 projects",
        "4 selected - research, embedded, graphics, games",
        SYSTEMS,
    )
    sys.exit(0 if ok else 1)
