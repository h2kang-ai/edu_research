#!/usr/bin/env python3
"""OpenAlex API 기반 논문 메타데이터 조회 및 SCIE/Top-tier 학회 자동 판별 스크립트."""

from __future__ import annotations

import argparse
import json
import sys
import urllib.parse
from pathlib import Path
from typing import Any

import requests
import yaml

ROOT = Path(__file__).resolve().parent.parent
VENUES_PATH = ROOT / "config" / "venues.yaml"


def load_venues() -> list[dict[str, Any]]:
    data = yaml.safe_load(VENUES_PATH.read_text(encoding="utf-8")) or {}
    venues = data.get("venues", {})
    return list(venues.get("scie_journals", [])) + list(venues.get("top_conferences", []))


def match_venue(raw_venue: str | None) -> tuple[str, str]:
    if not raw_venue:
        return ("Unknown", "Other")
    low = raw_venue.lower()
    for v in load_venues():
        candidates = [v.get("short", ""), v.get("full", "")] + list(v.get("aliases", []))
        for c in candidates:
            if c and c.lower() in low:
                return (v["short"], v.get("tier", "Other"))
    if "arxiv" in low:
        return ("arXiv", "Preprint")
    return (raw_venue, "Other")


def search_openalex(query: str, is_doi: bool = False) -> dict[str, Any] | None:
    headers = {"User-Agent": "edu_ws-literature-helper/1.0"}
    if is_doi:
        clean_doi = query.replace("https://doi.org/", "").strip()
        url = f"https://api.openalex.org/works/https://doi.org/{urllib.parse.quote(clean_doi)}"
        resp = requests.get(url, headers=headers, timeout=15)
        if resp.status_code == 200:
            return resp.json()
        return None
    url = "https://api.openalex.org/works"
    resp = requests.get(url, params={"search": query, "per-page": 3}, headers=headers, timeout=15)
    resp.raise_for_status()
    results = resp.json().get("results", [])
    return results[0] if results else None


def format_result(work: dict[str, Any]) -> dict[str, Any]:
    loc = work.get("primary_location") or {}
    source = loc.get("source") or {}
    raw_venue = source.get("display_name") or ""
    venue_short, venue_tier = match_venue(raw_venue)
    authors = [
        (a.get("author") or {}).get("display_name", "")
        for a in work.get("authorships", [])
        if (a.get("author") or {}).get("display_name")
    ]
    return {
        "title": work.get("title", ""),
        "authors": authors,
        "year": work.get("publication_year"),
        "venue": venue_short,
        "raw_venue": raw_venue,
        "venue_tier": venue_tier,
        "doi": (work.get("doi") or "").replace("https://doi.org/", ""),
        "url": work.get("doi") or loc.get("landing_page_url") or "",
        "cited_by_count": work.get("cited_by_count", 0),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Fetch paper metadata from OpenAlex and match SCIE/Top-tier venues.")
    parser.add_argument("query", help="Paper title or DOI")
    parser.add_argument("--doi", action="store_true", help="Treat query as DOI")
    parser.add_argument("--json", action="store_true", help="Output JSON instead of YAML")
    args = parser.parse_args()

    try:
        work = search_openalex(args.query, is_doi=args.doi)
    except Exception as exc:
        print(f"Error querying OpenAlex: {exc}", file=sys.stderr)
        return 1

    if not work:
        print("No matching paper found.", file=sys.stderr)
        return 1

    info = format_result(work)
    if args.json:
        print(json.dumps(info, ensure_ascii=False, indent=2))
    else:
        print(yaml.safe_dump(info, allow_unicode=True, sort_keys=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
