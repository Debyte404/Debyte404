#!/usr/bin/env python3
"""Fetch live GitHub data for the profile README graphics.

Writes api/data/stats.json. Runs in GitHub Actions with GITHUB_TOKEN; can also
run locally (unauthenticated, subject to the 60 req/h API limit).
"""
import json
import os
import re
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

USER = "Debyte404"
API = "https://api.github.com"
ROOT = Path(__file__).resolve().parent


def get(url, headers):
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def get_json(url, headers):
    return json.loads(get(url, headers).decode("utf-8"))


def fetch_contributions():
    url = f"https://github.com/users/{USER}/contributions"
    html = get(url, {"User-Agent": "Mozilla/5.0 (Debyte404 profile graphics)"}).decode("utf-8", "ignore")
    days = {}
    for d, lvl in re.findall(r'data-date="(\d{4}-\d{2}-\d{2})"[^>]*?data-level="([0-4])"', html):
        days[d] = int(lvl)
    m = re.search(r">\s*([\d,]+)\s+contributions\s+", html)
    total = int(m.group(1).replace(",", "")) if m else 0
    if not days:
        raise RuntimeError("no contribution calendar days found")
    return {"total": total, "days": [[d, days[d]] for d in sorted(days)]}


def fetch_stats():
    headers = {
        "User-Agent": "Debyte404-profile-graphics",
        "Accept": "application/vnd.github+json",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    user = get_json(f"{API}/users/{USER}", headers)

    repos = []
    page = 1
    while True:
        batch = get_json(f"{API}/users/{USER}/repos?per_page=100&sort=updated&page={page}", headers)
        repos.extend(batch)
        if len(batch) < 100 or page >= 5:
            break
        page += 1

    source = [r for r in repos if not r["fork"] and not r["archived"]]
    totals = {}
    for i, r in enumerate(source):
        # keep API usage sane if a user has hundreds of repositories
        if i >= 120:
            break
        langs = get_json(r["languages_url"], headers)
        for name, nbytes in langs.items():
            totals[name] = totals.get(name, 0) + nbytes
    languages = sorted(totals.items(), key=lambda kv: (-kv[1], kv[0]))

    old = {}
    data_path = ROOT / "data" / "stats.json"
    if data_path.exists():
        try:
            old = json.loads(data_path.read_text(encoding="utf-8"))
        except Exception:
            old = {}

    try:
        contributions = fetch_contributions()
    except Exception as exc:
        print(f"contributions fetch failed, keeping previous calendar: {exc}")
        contributions = old.get("contributions", {"total": 0, "days": []})

    return {
        "updated": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "profile": {
            "login": user["login"],
            "name": user.get("name") or user["login"],
            "bio": user.get("bio") or "",
            "followers": user["followers"],
            "following": user["following"],
            "public_repos": user["public_repos"],
            "created_at": user["created_at"],
        },
        "repos": {
            "total": len(repos),
            "source": len(source),
            "stars": sum(r["stargazers_count"] for r in repos),
            "bytes": sum(totals.values()),
        },
        "languages": [[k, v] for k, v in languages],
        "contributions": contributions,
        "oss_merged": old.get("oss_merged", 4),
        "production_prs": old.get("production_prs", "21+"),
    }


def write_stats(stats):
    data_path = ROOT / "data" / "stats.json"
    data_path.parent.mkdir(parents=True, exist_ok=True)
    data_path.write_text(json.dumps(stats, indent=2) + "\n", encoding="utf-8")
    return data_path


if __name__ == "__main__":
    write_stats(fetch_stats())
    print("wrote api/data/stats.json")
