#!/usr/bin/env python3
"""Validate seeds and data/banks.csv. Exits 1 on any error.

Checks:
  - seeds: required fields, known types, unique ids
  - data/banks.csv: required columns, unique ids, no empty name/website
"""
import csv
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TYPES = {"commercial", "investment-bank", "central-bank", "supranational", "neobank", "private-bank"}
REQUIRED_SEED = ("id", "name", "type", "country", "city", "website")
COLUMNS = [
    "id", "name", "type", "country", "city", "website",
    "tickers", "wikipedia", "founded", "employees_approx",
    "status", "source",
]

errors = []


def check_seeds():
    seen = set()
    for path in sorted((ROOT / "seeds").glob("*.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or []
        if not isinstance(data, list):
            errors.append(f"{path.name}: expected a list of records")
            continue
        for rec in data:
            if not isinstance(rec, dict):
                errors.append(f"{path.name}: record is not a mapping: {rec!r}")
                continue
            for field in REQUIRED_SEED:
                if not rec.get(field):
                    errors.append(f"{path.name}:{rec.get('id', '?')}: missing {field}")
            if rec.get("type") not in TYPES:
                errors.append(f"{path.name}:{rec.get('id', '?')}: unknown type {rec.get('type')!r}")
            if rec.get("id") in seen:
                errors.append(f"{path.name}: duplicate id {rec['id']}")
            seen.add(rec.get("id"))


def check_csv():
    path = ROOT / "data" / "banks.csv"
    if not path.exists():
        errors.append("data/banks.csv missing — run scripts/build.py")
        return
    with path.open(encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != COLUMNS:
            errors.append(f"banks.csv columns mismatch: {reader.fieldnames}")
            return
        ids = set()
        for i, row in enumerate(reader, start=2):
            if not row["id"]:
                errors.append(f"banks.csv line {i}: empty id")
            if row["id"] in ids:
                errors.append(f"banks.csv line {i}: duplicate id {row['id']}")
            ids.add(row["id"])
            if not row["name"]:
                errors.append(f"banks.csv line {i}: empty name")
            if not row["website"]:
                errors.append(f"banks.csv line {i}: empty website")
            if row["type"] not in TYPES:
                errors.append(f"banks.csv line {i}: unknown type {row['type']!r}")


def main():
    check_seeds()
    check_csv()
    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        sys.exit(1)
    print("ok: seeds and banks.csv valid")


if __name__ == "__main__":
    main()