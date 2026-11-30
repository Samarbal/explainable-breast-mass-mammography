# Explainable AI

Grad-CAM on the trained classifier, compared with CBIS-DDSM expert masks.

Before running experiments we pre-specify what a good explanation should do: the heatmap should concentrate on the mass, and the peak should fall inside the expert mask.

Quantitative checks (our target is Pesapane et al.'s Tier 2, internal quantitative evaluation):

- **Pointing Game:** is the highest-intensity heatmap location inside the mask?
- **Energy-in-ROI:** what fraction of heatmap energy sits inside the mask?

Optional if time allows: a deletion check, and Eigen-CAM on the detector.

Heatmaps are a quality-control signal, not a diagnosis. This package is a placeholder and contains no example maps or scores.
