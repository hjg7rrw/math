#!/usr/bin/env python3
"""Check one real Lean axiom log against its pinned upstream catalogue row."""
import argparse
import csv
import json
from pathlib import Path
from integrate import audit_log, require

ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def check(catalogue, symbol, log):
    rows = [r for r in csv.DictReader(catalogue.splitlines())
            if r.get("lean_name") == symbol]
    require(len(rows) == 1, "Expected one catalogue entry for " + symbol)
    axioms = [x.strip() for x in rows[0]["axioms"].split(",") if x.strip()]
    require(len(axioms) == len(set(axioms)) and set(axioms) <= ALLOWED,
            "Catalogue contains a duplicate or nonallowed axiom")
    return audit_log(log, {"smoke_theorem": symbol, "expected_axioms": axioms,
                          "run_id": "QT-INT-20261223-003"})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("catalogue", type=Path)
    parser.add_argument("symbol")
    parser.add_argument("log", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(check(args.catalogue.read_text(), args.symbol,
                               args.log.read_text()), sort_keys=True))
        return 0
    except (OSError, ValueError, KeyError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
