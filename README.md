# Explainable Deep Learning for Breast Mass Analysis in Mammography

Bachelor graduation project, Al-Aqsa University, Intelligence Systems and Computer Engineering.

We are building a reproducible baseline that detects breast masses in mammograms, classifies each mass as benign or malignant, and explains the classifier with Grad-CAM. This is not a new research method, and it is not a clinical tool.

**Academic research prototype. Not for clinical use.**

## Team

- Samar Balousha (repo owner, GitHub: [Samarbal](https://github.com/Samarbal))
- Abeer Turk
- Marah Qandeel
- Supervisor: Dr. Mohammed Naim (to be confirmed)

## Pipeline

The core pipeline is Detection, then Classification, then XAI. Segmentation is optional and is not required for the baseline.

```mermaid
flowchart LR
  A[Full mammogram] --> B["Detection<br/>YOLOv5n or YOLOv5s, 640x640<br/>CLAHE optional"]
  B --> C[Mass crop]
  C --> D["Classification<br/>ResNet-50 or EfficientNet"]
  D --> E[Grad-CAM]
  E --> F["Pointing Game and<br/>energy-in-ROI vs expert masks"]
  B -.-> G[Optional segmentation]
```

- **Detection** runs on the full mammogram and predicts a box around each mass.
- **Classification** is trained and scored in two settings: crops from expert ground-truth ROIs, and crops from the detector. That lets us separate classifier quality from detection errors.
- **XAI** uses Grad-CAM on the classifier. We check the heatmaps against CBIS-DDSM expert masks with the Pointing Game (is the peak inside the mask?) and energy-in-ROI (how much of the heatmap mass sits inside the mask).
- **Out of scope for the baseline:** calcifications, BI-RADS scoring, a "no cancer" screening decision, and any clinical deployment.

A realistic detection reference on CBIS-DDSM masses is mAP@0.5 around 0.50 (Manolakis et al., 2025; Prinzi et al., 2024). We will report our numbers honestly. We are not promising a target score.

## Repository layout

```
docs/           Proposal, literature notes, meeting templates
papers/         Citations, DOIs, and BibTeX for the six core papers (no PDFs)
data/           Dataset notes, official mass CSVs, manifests, and splits
                Images stay out of git; see data/README.md
scripts/        Manifest, patient splits, and overlap checks
src/            Planned training and evaluation code (scaffolding only)
notebooks/      Exploratory notebooks
experiments/    Run configs
results/        Metrics and figures produced by training (not committed if large)
demo/           Planned demo that shows the box, label, confidence, and heatmap
```

## Setup

```bash
git clone <repo-url> explainable-breast-mass-mammography
cd explainable-breast-mass-mammography
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

The official CBIS-DDSM mass CSVs are already in `data/metadata/`. Build the manifest and a patient-level train/val split (validation is 20% of official train patients, seed 42) with:

```bash
python scripts/build_manifest.py
python scripts/make_splits.py
python scripts/check_patient_overlap.py
```

Always split by the CSV `patient_id` column, not the DICOM Patient ID. In this collection the DICOM Patient ID is a per-image folder name such as `Mass-Training_P_00001_LEFT_CC`.

## Data (short version)

The main dataset is the **CBIS-DDSM mass subset**, official split, hosted by The Cancer Imaging Archive under CC BY 3.0. We verified the case-description CSVs:

| Split | Patients | Images | Rows (mass ROIs) |
| ----- | -------: | -----: | ---------------: |
| Train | 691 | 1,231 | 1,318 |
| Test  | 201 | 361 | 378 |
| Total | 892 | 1,592 | 1,696 |

Patient overlap between official train and test is zero. We treat `BENIGN_WITHOUT_CALLBACK` as benign. Do not merge the mass and calcification tables; some patients appear in both, which would leak if you combine the splits.

The image collection is large (about 163.5 GB for the full archive). Download only the mass full mammograms and mass ROI/cropped images with the TCIA/NBIA Data Retriever. Details, other datasets (VinDr-Mammo, INbreast, the Kaggle JPEG mirror), and licenses are in [data/README.md](data/README.md) and [scripts/download_cbis_ddsm.md](scripts/download_cbis_ddsm.md).

Do not commit DICOM or image files, model weights, or any dataset that forbids redistribution (VinDr-Mammo, INbreast).

## Current status

- November 2026: repository structure, literature list, and metadata scripts are in place.
- The written proposal is being shortened to a submission draft of about 8-10 pages. The final file belongs in `docs/proposal/`.
- Training and evaluation code in `src/` is still a placeholder. No experimental results yet.

## License

Code and our own documentation are under the MIT License (see [LICENSE](LICENSE)). Dataset files follow their original licenses. The CSVs under `data/metadata/` come from TCIA and are CC BY 3.0.
