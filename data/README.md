# Data

Images and DICOM files are not stored in git. This folder holds documentation, official case-description CSVs, the clean manifest, and patient-level splits.

**Do not redistribute VinDr-Mammo or INbreast.** CBIS-DDSM metadata may be kept here because TCIA releases it under CC BY 3.0.

## Folder conventions

| Path | What belongs here |
| ---- | ----------------- |
| `metadata/` | Official mass CSVs, plus `mass_manifest.csv` from `scripts/build_manifest.py` |
| `splits/` | `patient_splits.csv` from `scripts/make_splits.py` (train / val / test by `patient_id`) |
| `raw/` | Unmodified TCIA (or other) downloads, as they arrived |
| `interim/` | Converted or partially cleaned files (PNG conversions, QA notes) |
| `processed/` | Training-ready files (YOLO labels, classifier crops). Derived from train/val only when the step has a leak risk |

`.gitignore` ignores the contents of `raw/`, `interim/`, and `processed/`, and ignores image or DICOM files under `data/`. Keep a `.gitkeep` so the empty folders stay in the tree.

## Primary dataset: CBIS-DDSM masses

- Collection: [CBIS-DDSM on TCIA](https://www.cancerimagingarchive.net/collection/cbis-ddsm/)
- Citation: Lee et al., *Scientific Data* 4, 170177 (2017), <https://doi.org/10.1038/sdata.2017.177>
- Dataset DOI: [10.7937/K9/TCIA.2016.7O02S9CY](https://doi.org/10.7937/K9/TCIA.2016.7O02S9CY)
- License: CC BY 3.0
- Full collection size: about 163.51 GB (we only need the mass subset)

Download the images with the TCIA/NBIA Data Retriever and the official `.tcia` manifests. Step-by-step instructions are in [../scripts/download_cbis_ddsm.md](../scripts/download_cbis_ddsm.md).

The official mass case-description CSVs are already in `metadata/`, taken from the TCIA collection page:

- <https://www.cancerimagingarchive.net/wp-content/uploads/mass_case_description_train_set.csv>
- <https://www.cancerimagingarchive.net/wp-content/uploads/mass_case_description_test_set.csv>

Counts we measured from those CSVs (one row is one mass abnormality):

| Official split | Patients | Unique images | Rows |
| -------------- | -------: | ------------: | ---: |
| Train | 691 | 1,231 | 1,318 |
| Test  | 201 | 361 | 378 |
| Combined | 892 | 1,592 | 1,696 |

Patient overlap between official train and test is **zero**. Confirm it any time the CSVs change:

```bash
python scripts/check_patient_overlap.py
```

### How we use this set

- Mass cases only. Do not train the baseline on the calcification CSVs.
- Do not merge mass and calc tables. Some patients appear in both; combining them can leak if a patient is in mass-train and calc-test, or the other way around.
- Split on the CSV `patient_id` (for example `P_00001`), not the DICOM Patient ID. TCIA warns that DICOM Patient IDs are per-series names such as `Mass-Training_P_00001_LEFT_CC`, which makes the archive look as if it had 6,671 patients.
- Hold out 15-20% of official train patients for validation, stratified by a patient-level label (malignant if the patient has any malignant mass, otherwise benign). The official test set stays untouched. Default in `make_splits.py` is 20% with seed 42.
- Map `BENIGN_WITHOUT_CALLBACK` to `benign`.
- Derive YOLO boxes from the expert masks. When both a cropped image and a mask are present, identify the mask by its binary pixel content, not by the file name (the two DICOM files in a ROI folder are easy to mix up).
- CBIS-DDSM has no normal (lesion-free) screening images. Report detection as lesion localization, and do not make screening claims such as "no cancer present".

After a fresh clone:

```bash
python scripts/build_manifest.py
python scripts/make_splits.py --val-fraction 0.20 --seed 42
python scripts/check_patient_overlap.py
```

Those commands are already run in this snapshot, so `metadata/mass_manifest.csv` and `splits/patient_splits.csv` are present (553 train / 138 val / 201 test patients at seed 42).

## Other datasets

### Kaggle JPEG mirror (prototyping only)

[awsaf49/cbis-ddsm-breast-cancer-image-dataset](https://www.kaggle.com/datasets/awsaf49/cbis-ddsm-breast-cancer-image-dataset) is a roughly 5 GB JPEG conversion. It is convenient for writing and debugging code when you cannot download the official DICOMs yet. It is not the official release, so do not report final numbers from it. Switch to TCIA DICOMs (and our official-split manifest) before training models you plan to quote.

### VinDr-Mammo

- Paper: Nguyen et al., *Scientific Data* 10, 277 (2023), <https://doi.org/10.1038/s41597-023-02100-7>
- Access: PhysioNet. Each team member must sign the data use agreement.
- Useful later as a source of normal (no-finding) images, which CBIS-DDSM masses lack.
- Size is hundreds of gigabytes. **No redistribution:** do not put it in this repo or share a copy informally.

### INbreast

- Paper: Moreira et al., *Academic Radiology* 19(2), 236-248 (2012), <https://doi.org/10.1016/j.acra.2011.09.014>
- Access: request by email from Ines Domingues (`inesdomingues@gmail.com`) and complete a transfer agreement. Do not download unofficial copies.
- Small, fully digital, often used as an external test. Optional, and only after access is granted. **No redistribution.**

### CMMD

Chinese Mammography Database, lower priority for this project. Leave it until the CBIS-DDSM baseline is working.

## Next steps

1. Each teammate reads this file and the TCIA download guide.
2. Download only the four mass `.tcia` manifests (train/test full images and train/test ROI + cropped images).
3. Unpack into `data/raw/` and run a quick audit: every manifest row should have a matching image and a usable mask.
4. Build YOLO boxes from masks and write processed files under `data/processed/`, using `patient_splits.csv`.
