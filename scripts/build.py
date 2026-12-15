#!/usr/bin/env python3
"""Build data/banks.csv from seeds/ and the finance records of
../awesome_companies (kind: bank, investment-bank).

Run from the repository root:
    python scripts/build.py

Output: data/banks.csv, sorted by country then name. Also prints counts.
"""
import csv
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SEEDS = ROOT / "seeds"
OUT = ROOT / "data" / "banks.csv"
INDEX = ROOT / "docs" / "index.md"
COMPANIES = ROOT.parent / "awesome_companies" / "companies" / "finance"

COLUMNS = [
    "id", "name", "type", "country", "city", "website",
    "tickers", "wikipedia", "founded", "employees_approx",
    "status", "source",
]

TYPE_MAP = {
    "bank": "commercial",
    "investment-bank": "investment-bank",
    "central-bank": "central-bank",
    "supranational": "supranational",
    "neobank": "neobank",
    "private-bank": "private-bank",
}


def load_seeds():
    rows = []
    for path in sorted(SEEDS.glob("*.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or []
        for rec in data:
            if isinstance(rec, dict) and "id" in rec:
                rows.append({
                    "id": str(rec["id"]),
                    "name": str(rec.get("name") or ""),
                    "type": TYPE_MAP.get(rec.get("type"), str(rec.get("type") or "")),
                    "country": str(rec.get("country") or ""),
                    "city": str(rec.get("city") or ""),
                    "website": str(rec.get("website") or ""),
                    "tickers": "",
                    "wikipedia": "",
                    "founded": "",
                    "employees_approx": "",
                    "status": "active",
                    "source": f"seeds/{path.name}",
                })
    return rows


def load_companies():
    rows = []
    if not COMPANIES.is_dir():
        print(f"note: {COMPANIES} not found, skipping import", file=sys.stderr)
        return rows
    for path in sorted(COMPANIES.glob("*.yaml")):
        try:
            rec = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError:
            continue
        if rec.get("kind") not in ("bank", "investment-bank"):
            continue
        if rec.get("status") == "closed":
            continue
        links = rec.get("links") or {}
        rows.append({
            "id": rec.get("id") or path.stem,
            "name": rec.get("name", ""),
            "type": TYPE_MAP.get(rec.get("kind"), rec.get("kind", "")),
            "country": (rec.get("hq") or {}).get("country", ""),
            "city": (rec.get("hq") or {}).get("city", ""),
            "website": rec.get("website", "") or "",
            "tickers": ";".join(rec.get("tickers") or []),
            "wikipedia": links.get("wikipedia", "") or "",
            "founded": rec.get("founded") or "",
            "employees_approx": rec.get("employees_approx") or "",
            "status": rec.get("status", "active"),
            "source": "awesome_companies",
        })
    return rows


def dedupe(rows):
    """Seeds win over the companies import (they may carry fresher data)."""
    best = {}
    for row in rows:
        key = row["id"]
        prev = best.get(key)
        if prev is None or (prev["source"] == "awesome_companies" and row["source"].startswith("seeds")):
            best[key] = row
    return best


def main():
    rows = dedupe(load_companies() + load_seeds())
    by_country = {k: v for k, v in rows.items()}
    ordered = sorted(by_country.values(), key=lambda r: (r["country"], r["name"].lower()))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(ordered)

    types = {}
    countries = set()
    for r in ordered:
        types[r["type"]] = types.get(r["type"], 0) + 1
        if r["country"]:
            countries.add(r["country"])

    write_index(ordered)

    print(f"wrote {OUT.relative_to(ROOT)}: {len(ordered)} banks")
    for t, n in sorted(types.items()):
        print(f"  {t}: {n}")
    print(f"  countries/regions: {len(countries)}")


def write_index(rows):
    """Generated table of every bank, grouped by country."""
    TYPE_ORDER = {
        "central-bank": 0,
        "supranational": 1,
        "commercial": 2,
        "private-bank": 3,
        "investment-bank": 4,
        "neobank": 5,
    }
    lines = [
        "# Banks by country",
        "",
        "Generated from `seeds/` and the sibling `awesome_companies` finance records.",
        "Do not edit by hand — change the sources and run `python scripts/build.py`.",
        "",
    ]
    by_country = {}
    for row in rows:
        by_country.setdefault(row["country"] or "(unknown)", []).append(row)
    for country in sorted(by_country, key=str.lower):
        entries = sorted(
            by_country[country],
            key=lambda r: (TYPE_ORDER.get(r["type"], 9), r["name"].lower()),
        )
        lines.append(f"## {country} ({len(entries)})")
        lines.append("")
        lines.append("| Bank | Type | City | Website |")
        lines.append("|---|---|---|---|")
        for row in entries:
            site = f"[link]({row['website']})" if row["website"] else "—"
            city = row["city"] or "—"
            lines.append(f"| {row['name']} | {row['type']} | {city} | {site} |")
        lines.append("")
    INDEX.parent.mkdir(parents=True, exist_ok=True)
    INDEX.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {INDEX.relative_to(ROOT)}")


if __name__ == "__main__":
    main()