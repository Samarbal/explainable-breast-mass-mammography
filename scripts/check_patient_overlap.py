#!/usr/bin/env python3
"""Check that CBIS-DDSM mass splits do not share patients.

By default this checks the official train and test CSVs. If a patient split
file from make_splits.py is provided, it also checks train, val, and test
against each other.

A non-zero exit code means overlap was found.
"""

from __future__ import annotations

import argparse
import sys
from itertools import combinations
from pathlib import Path

import pandas as pd


def unique_patients(csv_path: Path) -> set[str]:
    df = pd.read_csv(csv_path)
    if "patient_id" not in df.columns:
        raise ValueError(f"{csv_path} has no patient_id column")
    return set(df["patient_id"].astype(str).str.strip())


def load_split_groups(splits_path: Path) -> dict[str, set[str]]:
    df = pd.read_csv(splits_path)
    required = {"patient_id", "split"}
    if not required.issubset(df.columns):
        raise ValueError(f"{splits_path} must have columns {sorted(required)}")
    groups = {}
    for split, part in df.groupby("split"):
        groups[str(split)] = set(part["patient_id"].astype(str).str.strip())
    return groups


def report_overlap(name_a: str, ids_a: set[str], name_b: str, ids_b: set[str]) -> int:
    overlap = sorted(ids_a & ids_b)
    print(f"{name_a} vs {name_b}: {len(overlap)} overlapping patients")
    if overlap:
        preview = ", ".join(overlap[:20])
        extra = "" if len(overlap) <= 20 else f" ... ({len(overlap)} total)"
        print(f"  {preview}{extra}")
    return len(overlap)


def parse_args() -> argparse.Namespace:
    repo_root = Path(__file__).resolve().parents[1]
    meta = repo_root / "data" / "metadata"
    parser = argparse.ArgumentParser(
        description="Check patient overlap in official CSVs and optional generated splits."
    )
    parser.add_argument(
        "--train-csv",
        type=Path,
        default=meta / "mass_case_description_train_set.csv",
        help="Official mass training CSV.",
    )
    parser.add_argument(
        "--test-csv",
        type=Path,
        default=meta / "mass_case_description_test_set.csv",
        help="Official mass test CSV.",
    )
    parser.add_argument(
        "--splits",
        type=Path,
        default=repo_root / "data" / "splits" / "patient_splits.csv",
        help="Optional patient split file from make_splits.py. Skipped if missing.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    problems = 0

    train_ids = unique_patients(args.train_csv)
    test_ids = unique_patients(args.test_csv)
    print(f"official train: {len(train_ids)} patients")
    print(f"official test:  {len(test_ids)} patients")
    problems += report_overlap("official train", train_ids, "official test", test_ids)

    if args.splits.exists():
        print(f"\nchecking {args.splits}")
        groups = load_split_groups(args.splits)
        for name, ids in groups.items():
            print(f"  {name}: {len(ids)} patients")
        for (name_a, ids_a), (name_b, ids_b) in combinations(groups.items(), 2):
            problems += report_overlap(name_a, ids_a, name_b, ids_b)

        if "test" in groups and groups["test"] != test_ids:
            only_file = sorted(groups["test"] - test_ids)
            only_official = sorted(test_ids - groups["test"])
            print("warning: generated test patients do not match the official test set")
            if only_file:
                print(f"  in splits but not official test: {len(only_file)}")
            if only_official:
                print(f"  in official test but not splits: {len(only_official)}")
            problems += 1
    else:
        print(f"\nno split file at {args.splits} (skipping train/val/test check)")

    if problems:
        print(f"\nFAILED: found {problems} overlap or consistency problem(s)")
        return 1

    print("\nOK: no patient overlap found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
