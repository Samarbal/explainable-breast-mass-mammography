#!/usr/bin/env python3
"""Create a patient-grouped train/val split from the official CBIS-DDSM train set.

The official test patients stay in test. Validation is drawn only from official
train patients (default 20%, allowed range 15-20%). Patients are stratified by
a single label: malignant if the patient has any malignant mass, otherwise
benign. Use the CSV patient_id, not the DICOM Patient ID.

Augmentation, if you add it later, should be applied only after this split and
only on training rows.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import random

import pandas as pd

ALLOWED_VAL_RANGE = (0.15, 0.20)


def patient_table(manifest: pd.DataFrame) -> pd.DataFrame:
    train_rows = manifest[manifest["official_split"] == "train"].copy()
    if train_rows.empty:
        raise ValueError("Manifest has no official_split == 'train' rows.")

    def collapse(group: pd.DataFrame) -> pd.Series:
        labels = set(group["pathology"])
        if "malignant" in labels:
            stratify_label = "malignant"
        else:
            stratify_label = "benign"
        return pd.Series(
            {
                "stratify_label": stratify_label,
                "n_rows": len(group),
                "n_images": group["image_path"].nunique(),
                "has_both_labels": int(labels == {"benign", "malignant"}),
            }
        )

    return (
        train_rows.groupby("patient_id", sort=True)
        .apply(collapse, include_groups=False)
        .reset_index()
    )


def assign_splits(
    manifest: pd.DataFrame, val_fraction: float, seed: int
) -> pd.DataFrame:
    if not (ALLOWED_VAL_RANGE[0] <= val_fraction <= ALLOWED_VAL_RANGE[1]):
        raise ValueError(
            f"val_fraction must be between {ALLOWED_VAL_RANGE[0]} and "
            f"{ALLOWED_VAL_RANGE[1]} (received {val_fraction})."
        )

    patients = patient_table(manifest)
    val_ids = set()
    rng = random.Random(seed)
    for label, part in patients.groupby("stratify_label"):
        ids = part["patient_id"].tolist()
        rng.shuffle(ids)
        n_val = int(round(len(ids) * val_fraction))
        n_val = min(max(n_val, 0), len(ids))
        val_ids.update(ids[:n_val])

    assignment = patients.copy()
    assignment["split"] = "train"
    assignment.loc[assignment["patient_id"].isin(val_ids), "split"] = "val"

    test_rows = manifest[manifest["official_split"] == "test"]
    test_patients = (
        test_rows.groupby("patient_id", sort=True)
        .apply(
            lambda g: pd.Series(
                {
                    "stratify_label": (
                        "malignant" if "malignant" in set(g["pathology"]) else "benign"
                    ),
                    "n_rows": len(g),
                    "n_images": g["image_path"].nunique(),
                    "has_both_labels": int(set(g["pathology"]) == {"benign", "malignant"}),
                    "split": "test",
                }
            ),
            include_groups=False,
        )
        .reset_index()
    )

    splits = pd.concat([assignment, test_patients], ignore_index=True)
    splits = splits[
        [
            "patient_id",
            "split",
            "stratify_label",
            "n_rows",
            "n_images",
            "has_both_labels",
        ]
    ].sort_values(["split", "patient_id"]).reset_index(drop=True)
    return splits


def summarize(splits: pd.DataFrame) -> str:
    lines = []
    for split in ("train", "val", "test"):
        part = splits[splits["split"] == split]
        lines.append(
            f"{split}: {len(part)} patients, {int(part['n_images'].sum())} images, "
            f"{int(part['n_rows'].sum())} rows"
        )
        labels = part["stratify_label"].value_counts().to_dict()
        both = int(part["has_both_labels"].sum())
        lines.append(f"  patient labels (any-malignant rule): {labels}")
        lines.append(f"  patients with both benign and malignant rows: {both}")
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    repo_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(
        description="Make a patient-grouped train/val split from official train patients."
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=repo_root / "data" / "metadata" / "mass_manifest.csv",
        help="Manifest from build_manifest.py.",
    )
    parser.add_argument(
        "--val-fraction",
        type=float,
        default=0.20,
        help="Fraction of official train patients to hold out for validation (0.15-0.20).",
    )
    parser.add_argument("--seed", type=int, default=42, help="Random seed.")
    parser.add_argument(
        "--output",
        type=Path,
        default=repo_root / "data" / "splits" / "patient_splits.csv",
        help="Output patient-level split table.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    manifest = pd.read_csv(args.manifest)
    splits = assign_splits(manifest, args.val_fraction, args.seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    splits.to_csv(args.output, index=False)
    print(
        f"Wrote {len(splits)} patients to {args.output} "
        f"(val_fraction={args.val_fraction}, seed={args.seed})"
    )
    print(summarize(splits))


if __name__ == "__main__":
    main()
