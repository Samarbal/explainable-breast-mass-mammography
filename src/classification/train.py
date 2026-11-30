"""Training entry point for the mass classifier.

Planned work: load crops, apply train-only augmentation after the patient
split, fine-tune ResNet-50 or EfficientNet, and evaluate GT ROI and
predicted-ROI protocols separately. Not implemented yet.
"""


def train(*args, **kwargs):
    raise NotImplementedError(
        "Classifier training is not implemented yet. "
        "See src/classification/README.md."
    )
