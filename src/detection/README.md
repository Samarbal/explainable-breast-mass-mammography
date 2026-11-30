# Detection

Train a YOLOv5 nano or small model to place a box around each mass on the full mammogram.

Planned setup (see `experiments/configs/yolov5_mass.yaml`):

- Input size 640x640
- CLAHE as an optional preprocessing flag, off by default
- Boxes derived from expert masks
- Train and validate with the patient-level split in `data/splits/patient_splits.csv`
- Metrics: precision, recall, mAP@0.5 (and mAP@0.5:0.95 if easy to add)

A published reference point on CBIS-DDSM masses is mAP@0.5 around 0.50. That is a comparison, not a promise.

This package is a placeholder. No trained weights and no reported scores live here.
