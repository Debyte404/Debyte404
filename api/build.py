#!/usr/bin/env python3
"""Refresh data and render every README graphic.

    python api/build.py             # fetch live GitHub data + render
    python api/build.py --offline   # render from api/data/stats.json only
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import fetch  # noqa: E402
import render  # noqa: E402


def load_stats(offline: bool):
    data_path = ROOT / "data" / "stats.json"
    old = json.loads(data_path.read_text(encoding="utf-8")) if data_path.exists() else None
    if offline:
        if old is None:
            raise SystemExit("api/data/stats.json is missing; run without --offline first")
        return old
    try:
        stats = fetch.fetch_stats()
        fetch.write_stats(stats)
        return stats
    except Exception as exc:
        print(f"fetch failed ({exc}); falling back to cached api/data/stats.json")
        if old is None:
            raise
        return old


def main():
    offline = "--offline" in sys.argv
    stats = load_stats(offline)
    written = render.render_all(stats, ROOT)
    for name in written:
        print(f"wrote api/{name}")


if __name__ == "__main__":
    main()
