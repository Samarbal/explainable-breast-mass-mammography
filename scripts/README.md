# Scripts

Small command-line tools for metadata and splits. They only need pandas (and the Python standard library). Training code will live under `src/` later.

| Script | Purpose |
| ------ | ------- |
| `build_manifest.py` | Read the official mass CSVs, clean paths, map pathology, write `data/metadata/mass_manifest.csv` |
| `make_splits.py` | From official train patients, hold out 15-20% for validation, stratified and grouped by `patient_id`. Official test patients stay in test. |
| `check_patient_overlap.py` | Fail if official train/test or the generated train/val/test groups share a patient |
| `download_cbis_ddsm.md` | How to fetch the DICOM images with the TCIA Data Retriever |

Examples (paths default to the locations above):

```bash
python scripts/build_manifest.py \
  --train data/metadata/mass_case_description_train_set.csv \
  --test data/metadata/mass_case_description_test_set.csv \
  --output data/metadata/mass_manifest.csv

python scripts/make_splits.py \
  --manifest data/metadata/mass_manifest.csv \
  --val-fraction 0.20 \
  --seed 42 \
  --output data/splits/patient_splits.csv

python scripts/check_patient_overlap.py \
  --train-csv data/metadata/mass_case_description_train_set.csv \
  --test-csv data/metadata/mass_case_description_test_set.csv \
  --splits data/splits/patient_splits.csv
```

Pathology mapping used in the manifest: `BENIGN` and `BENIGN_WITHOUT_CALLBACK` become `benign`; `MALIGNANT` becomes `malignant`.

For the validation split, a patient is labeled malignant if any of their mass rows is malignant, otherwise benign. A few patients have both labels (18 in the official mass CSVs). That rule is only for stratification; row-level labels are unchanged.

If you change the seed or the validation fraction, rerun the overlap check and commit the new `patient_splits.csv` with a short note in the commit message.
