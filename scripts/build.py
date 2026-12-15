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
}


def load_seeds():
    rows = []
    for path in sorted(SEEDS.glob("*.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or []
        for rec in data:
            if isinstance(rec, dict) and "id" in rec:
                rows.append({
                    "id": rec["id"],
                    "name": rec.get("name", ""),
                    "type": TYPE_MAP.get(rec.get("type"), rec.get("type", "")),
                    "country": rec.get("country", ""),
                    "city": rec.get("city", ""),
                    "website": rec.get("website", ""),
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
    print(f"wrote {OUT.relative_to(ROOT)}: {len(ordered)} banks")
    for t, n in sorted(types.items()):
        print(f"  {t}: {n}")
    print(f"  countries/regions: {len(countries)}")


if __name__ == "__main__":
    main()