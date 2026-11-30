# Segmentation (optional)

Not part of the core baseline. If time and compute allow, we may add a lightweight segmenter (U-Net style, or a small model in the spirit of SegDSC_90 from Manolakis et al.) on detector crops or full images, and report Dice and IoU against expert masks.

Skip this package until detection, classification, and Grad-CAM evaluation are working.
