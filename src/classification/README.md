# Classification

Fine-tune ResNet-50 or EfficientNet to classify a mass crop as benign or malignant.

We will score two protocols with the same model code:

1. **GT ROI:** crops from expert boxes or masks. This is the classifier on its own.
2. **Predicted ROI:** crops from the detector. This is the system as a whole, including missed or poorly cropped masses.

The decision threshold is chosen on the validation set, not on test. Report ROC-AUC, sensitivity, specificity, F1, and a confusion matrix. Do not quote accuracy alone.

See `experiments/configs/classifier.yaml`. This package is a placeholder.
