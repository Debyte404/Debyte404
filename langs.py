#!/usr/bin/env python3
"""Render languages.svg from the GitHub API (bytes across public source repos).

    python langs.py
    python langs.py --data langs.json   # offline render from saved data

Data format: {"repos": int, "total": int, "languages": [[name, bytes], ...]}
"""
import json
import sys
import urllib.request
from datetime import date

W, H = 840, 218
PAD = 26
USER = "Debyte404"
COLORS = {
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
    "C": "#555555",
    "HLSL": "#aace60",
    "Other": "#6e7681",
}
KEEP = 6  # named slices; the rest becomes Other


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Debyte404-profile-readme"})
    with urllib.request.urlopen(req) as r:
        return json.load(r)


def fetch():
    repos = get(f"https://api.github.com/users/{USER}/repos?per_page=100&sort=updated")
    repos = [r for r in repos if not r["fork"] and not r["archived"]]
    totals = {}
    for r in repos:
        for name, nbytes in get(r["languages_url"]).items():
            totals[name] = totals.get(name, 0) + nbytes
    total = sum(totals.values())
    langs = sorted(totals.items(), key=lambda kv: -kv[1])
    return {"repos": len(repos), "total": total, "languages": langs}


def fmt_bytes(n):
    return f"{n / (1024 * 1024):.1f} MB"


def render(data, out="languages.svg"):
    total = data["total"]
    langs = data["languages"]
    named = langs[:KEEP]
    rest = sum(b for _, b in langs[KEEP:])
    slices = [(name, n, COLORS.get(name, "#6e7681")) for name, n in named]
    if rest:
        slices.append(("Other", rest, COLORS["Other"]))

    x0, y0, bw, bh = PAD, 78, W - 2 * PAD, 24
    p = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="Language distribution across {data["repos"]} public source repositories, by bytes">',
        f'<title>Languages by bytes across {data["repos"]} public source repositories</title>',
        "<defs>",
        '  <radialGradient id="bg" cx="14%" cy="0%" r="90%">',
        '    <stop offset="0" stop-color="#161f2c"/>',
        '    <stop offset="1" stop-color="#0d1117"/>',
        "  </radialGradient>",
        f'  <clipPath id="bar"><rect x="{x0}" y="{y0}" width="{bw}" height="{bh}" rx="6"/></clipPath>',
        "</defs>",
        "<style>",
        '  .m { font-family: ui-monospace, "SF Mono", SFMono-Regular, Menlo, Consolas,'
        ' "Liberation Mono", monospace }',
        "  .prompt { fill: #7d8590; font-size: 14px }",
        "  .name { fill: #e6edf3; font-size: 15px; font-weight: 600 }",
        "  .pct { fill: #8b949e; font-size: 15px }",
        "  .meta { fill: #7d8590; font-size: 13px }",
        "  .seg { animation: grow 1.1s cubic-bezier(.2,.8,.2,1) both }",
        "  @keyframes grow { from { transform: scaleX(0) } to { transform: scaleX(1) } }",
        "  @media (prefers-reduced-motion: reduce) { .seg { animation: none } }",
        "</style>",
        f'<rect width="{W}" height="{H}" rx="12" fill="url(#bg)"/>',
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="11.5" fill="none" stroke="#30363d"/>',
        '<circle cx="24" cy="24" r="5" fill="#ff5f57"/>'
        '<circle cx="42" cy="24" r="5" fill="#febc2e"/>'
        '<circle cx="60" cy="24" r="5" fill="#28c840"/>',
        f'<text class="m prompt" x="84" y="29">~ $ gh api /repos/{USER}/*/languages | sum</text>',
        f'<line x1="16" y1="48" x2="{W - 16}" y2="48" stroke="#21262d"/>',
        '<g clip-path="url(#bar)">',
    ]
    x = x0
    for i, (name, nbytes, color) in enumerate(slices):
        w = bw * nbytes / total
        if i == len(slices) - 1:
            w = x0 + bw - x
        p.append(
            f'  <rect class="seg" x="{x:.2f}" y="{y0}" width="{w:.2f}" height="{bh}" fill="{color}" '
            f'style="transform-origin:{x:.2f}px {y0}px;animation-delay:{i * 0.07:.2f}s"/>'
        )
        x += w
    p.append("</g>")

    for i, (name, nbytes, color) in enumerate(slices):
        col = i % 4
        row = i // 4
        x = PAD + col * 202
        y = 143 + row * 30
        pct = 100.0 * nbytes / total
        p.append(f'<circle cx="{x + 5}" cy="{y - 5}" r="4.5" fill="{color}"/>')
        p.append(
            f'<text class="m" x="{x + 18}" y="{y}">'
            f'<tspan class="name">{name}</tspan><tspan class="pct" dx="8">{pct:.1f}%</tspan></text>'
        )

    stamp = date.today().isoformat()
    p += [
        f'<text class="m meta" x="{PAD}" y="204">live from the GitHub API</text>',
        f'<text class="m meta" x="{W - PAD}" y="204" text-anchor="end">'
        f'{data["repos"]} source repos - {fmt_bytes(total)} - regenerated {stamp}</text>',
        "</svg>",
    ]
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(p) + "\n")
    print(f"{out}: {len(slices)} slices, {data['repos']} repos, {fmt_bytes(total)}")


if __name__ == "__main__":
    if "--data" in sys.argv:
        data = json.load(open(sys.argv[sys.argv.index("--data") + 1], encoding="utf-8"))
    else:
        data = fetch()
    render(data)
