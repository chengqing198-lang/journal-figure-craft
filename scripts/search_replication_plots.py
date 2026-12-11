"""Open-license scientific replication plotting code miner (GitHub & Zenodo).

Searches public GitHub repositories and Zenodo records for open-license
scientific replication packages matching a target journal & plot type, so
agents can inspect real published ggplot2 / matplotlib visual grammar instead
of inventing AI-style infographic figures.

Usage:
    python search_replication_plots.py --query "Ecological Economics hedonic matplotlib" --limit 8
    python search_replication_plots.py --query "Water Resources Research hydrograph ggplot2" --lang R
"""
import argparse
import json
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request


def fetch_json(url: str, timeout: int = 15):
    accept = "application/vnd.github+json" if "api.github.com" in url else "application/json"
    curl_bin = shutil.which("curl.exe") or shutil.which("curl")
    if curl_bin:
        for cmd in (
            [curl_bin, "-sSL", "--max-time", str(timeout), "-H", "User-Agent: JournalFigureCraft/1.0", "-H", f"Accept: {accept}", url],
            [curl_bin, "-sSL", "--noproxy", "*", "--max-time", str(timeout), "-H", "User-Agent: JournalFigureCraft/1.0", "-H", f"Accept: {accept}", url],
        ):
            res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
            if res.returncode == 0 and res.stdout.strip().startswith("{"):
                return json.loads(res.stdout)
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "JournalFigureCraft/1.0",
            "Accept": "application/vnd.github+json",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def search_github_repos(query: str, lang: str | None, limit: int):
    q = query.strip()
    if lang:
        q += f" language:{lang}"
    params = urllib.parse.urlencode({"q": q, "sort": "stars", "order": "desc", "per_page": limit})
    url = f"https://api.github.com/search/repositories?{params}"
    data = fetch_json(url)
    out = []
    for item in data.get("items", []):
        lic = (item.get("license") or {}).get("spdx_id") or "UNSPECIFIED"
        out.append({
            "source": "github",
            "full_name": item.get("full_name"),
            "html_url": item.get("html_url"),
            "language": item.get("language"),
            "license": lic,
            "stars": item.get("stargazers_count", 0),
            "updated_at": item.get("updated_at"),
            "description": (item.get("description") or "")[:180],
        })
    return out


def search_zenodo(query: str, limit: int):
    params = urllib.parse.urlencode({"q": query, "type": "software", "size": limit})
    url = f"https://zenodo.org/api/records?{params}"
    data = fetch_json(url)
    out = []
    for hit in data.get("hits", {}).get("hits", []):
        meta = hit.get("metadata", {})
        lic = (meta.get("license") or {}).get("id") or "UNSPECIFIED"
        out.append({
            "source": "zenodo",
            "title": (meta.get("title") or "")[:140],
            "doi": hit.get("doi"),
            "html_url": (hit.get("links") or {}).get("self_html") or f"https://doi.org/{hit.get('doi')}",
            "license": lic,
            "publication_date": meta.get("publication_date"),
        })
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--query", required=True, help="Journal + plot keywords, e.g. 'event study DiD matplotlib'")
    ap.add_argument("--lang", default=None, help="Optional GitHub language filter: Python or R")
    ap.add_argument("--limit", type=int, default=6)
    args = ap.parse_args()

    result = {"query": args.query, "github": [], "zenodo": [], "errors": []}
    try:
        result["github"] = search_github_repos(args.query, args.lang, args.limit)
    except Exception as e:
        result["errors"].append(f"github: {e}")
    try:
        result["zenodo"] = search_zenodo(args.query, min(args.limit, 5))
    except Exception as e:
        result["errors"].append(f"zenodo: {e}")

    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
