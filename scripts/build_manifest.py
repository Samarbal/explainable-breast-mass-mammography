#!/usr/bin/env python3
"""Build a clean row-level manifest from the official CBIS-DDSM mass CSVs.

Each output row is one mass abnormality. Paths are cleaned (the official CSVs
sometimes wrap file paths across lines). Pathology is mapped so that
BENIGN_WITHOUT_CALLBACK is treated as benign.

Split on the CSV patient_id column, not the DICOM Patient ID. In CBIS-DDSM the
DICOM Patient ID looks like Mass-Training_P_00001_LEFT_CC and is not unique
per person.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

PATHOLOGY_MAP = {
    "BENIGN": "benign",
    "BENIGN_WITHOUT_CALLBACK": "benign",
    "MALIGNANT": "malignant",
}

COLUMN_RENAME = {
    "patient_id": "patient_id",
    "breast_density": "breast_density",
    "left or right breast": "laterality",
    "image view": "view",
    "abnormality id": "abnormality_id",
    "abnormality type": "abnormality_type",
    "mass shape": "mass_shape",
    "mass margins": "mass_margins",
    "assessment": "assessment",
    "pathology": "pathology_raw",
    "subtlety": "subtlety",
    "image file path": "image_path",
    "cropped image file path": "cropped_image_path",
    "ROI mask file path": "roi_mask_path",
}

PATH_COLUMNS = ("image_path", "cropped_image_path", "roi_mask_path")


def clean_cell(value) -> str:
    if pd.isna(value):
        return ""
    return " ".join(str(value).replace("\\", "/").split()).strip().strip('"')


def load_official_csv(path: Path, official_split: str) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"CSV not found: {path}")

    df = pd.read_csv(path)
    missing = [col for col in COLUMN_RENAME if col not in df.columns]
    if missing:
        raise ValueError(f"{path} is missing expected columns: {missing}")

    df = df.rename(columns=COLUMN_RENAME)
    for col in df.columns:
        if df[col].dtype == object:
            df[col] = df[col].map(clean_cell)

    df["official_split"] = official_split
    df["pathology"] = df["pathology_raw"].str.upper().map(PATHOLOGY_MAP)
    unknown = df[df["pathology"].isna()]["pathology_raw"].unique().tolist()
    if unknown:
        raise ValueError(f"Unmapped pathology values in {path}: {unknown}")

    df["abnormality_id"] = pd.to_numeric(df["abnormality_id"], errors="raise")
    df["laterality"] = df["laterality"].str.upper()
    df["view"] = df["view"].str.upper()
    return df


def build_manifest(train_csv: Path, test_csv: Path) -> pd.DataFrame:
    frames = [
        load_official_csv(train_csv, "train"),
        load_official_csv(test_csv, "test"),
    ]
    manifest = pd.concat(frames, ignore_index=True)
    column_order = [
        "patient_id",
        "official_split",
        "laterality",
        "view",
        "abnormality_id",
        "abnormality_type",
        "pathology_raw",
        "pathology",
        "breast_density",
        "mass_shape",
        "mass_margins",
        "assessment",
        "subtlety",
        "image_path",
        "cropped_image_path",
        "roi_mask_path",
    ]
    return manifest[column_order]


def summarize(manifest: pd.DataFrame) -> str:
    lines = []
    for split, part in manifest.groupby("official_split", sort=False):
        n_patients = part["patient_id"].nunique()
        n_images = part["image_path"].nunique()
        n_rows = len(part)
        lines.append(
            f"{split}: {n_patients} patients, {n_images} images, {n_rows} rows"
        )
        counts = part["pathology"].value_counts().to_dict()
        lines.append(f"  labels: {counts}")
    train_ids = set(manifest.loc[manifest["official_split"] == "train", "patient_id"])
    test_ids = set(manifest.loc[manifest["official_split"] == "test", "patient_id"])
    overlap = sorted(train_ids & test_ids)
    lines.append(f"patient overlap between official train and test: {len(overlap)}")
    if overlap:
        lines.append(f"  overlapping ids: {overlap}")
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    repo_root = Path(__file__).resolve().parents[1]
    default_meta = repo_root / "data" / "metadata"
    parser = argparse.ArgumentParser(
        description="Build a clean CBIS-DDSM mass manifest from the official CSVs."
    )
    parser.add_argument(
        "--train",
        type=Path,
        default=default_meta / "mass_case_description_train_set.csv",
        help="Official mass training CSV.",
    )
    parser.add_argument(
        "--test",
        type=Path,
        default=default_meta / "mass_case_description_test_set.csv",
        help="Official mass test CSV.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=default_meta / "mass_manifest.csv",
        help="Output manifest CSV.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    manifest = build_manifest(args.train, args.test)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    manifest.to_csv(args.output, index=False)
    print(f"Wrote {len(manifest)} rows to {args.output}")
    print(summarize(manifest))


if __name__ == "__main__":
    main()
