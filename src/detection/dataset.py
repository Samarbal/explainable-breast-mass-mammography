"""Dataset helpers for YOLO training.

Planned work: read the mass manifest, attach the patient split, convert mask
contours to YOLO boxes, and write or load a YOLO dataset directory under
data/processed/. Not implemented yet.
"""


def build_yolo_dataset(*args, **kwargs):
    raise NotImplementedError(
        "Detection dataset export is not implemented yet. "
        "See src/detection/README.md."
    )
