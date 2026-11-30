# Common utilities

Shared helpers used by detection, classification, XAI, and (if we add it) segmentation.

Planned contents:

- Path resolution against `data/` and the manifest
- Seed helpers
- Pathology label mapping (`BENIGN_WITHOUT_CALLBACK` -> benign)
- Image I/O for DICOM and PNG, including windowing or 8-bit conversion
- Joining row-level records to `patient_splits.csv`

Nothing here is wired up yet. Prefer small, tested functions over a large toolkit.
