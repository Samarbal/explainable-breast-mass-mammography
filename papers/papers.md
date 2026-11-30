# Paper list

## Core papers

### 1. Manolakis et al., 2025

Manolakis, D., Bizopoulos, P., Lalas, A., and Votis, K. (2025). A Two-Stage Lightweight Deep Learning Framework for Mass Detection and Segmentation in Mammograms Using YOLOv5 and Depthwise SegNet. *Journal of Imaging Informatics in Medicine*, 38(6), 3852-3867.

- DOI: <https://doi.org/10.1007/s10278-025-01471-0>
- Open access (CC BY 4.0): <https://link.springer.com/article/10.1007/s10278-025-01471-0>
- Relevance: Lightweight YOLOv5n detector and a realistic CBIS-DDSM mAP@0.50 around 50.3%; design cue for optional segmentation.

### 2. Liao and Aagaard, 2024

Liao, L., and Aagaard, E. M. (2024). An open codebase for enhancing transparency in deep learning-based breast cancer diagnosis utilizing CBIS-DDSM data. *Scientific Reports*, 14, 27318.

- DOI: <https://doi.org/10.1038/s41598-024-78648-0>
- Open access (CC BY-NC-ND 4.0): <https://www.nature.com/articles/s41598-024-78648-0>
- Relevance: Open classification pipeline on CBIS-DDSM mass crops with ResNet-50 (best AUC 0.74) and a clear preprocessing recipe.

### 3. Obaid et al., 2026

Obaid, M., Odeh, S. M., Ashqar, H. I., Abumwais, A., and Hodrob, R. (2026). Deep transfer learning for breast cancer detection in underserved regions. *Frontiers in Oncology*, 16, 1828664.

- DOI: <https://doi.org/10.3389/fonc.2026.1828664>
- Open access (CC BY 4.0): <https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2026.1828664/full>
- Relevance: ROI classification plus Grad-CAM, tested in a Palestinian hospital setting. Treat the small external set as a proof of concept, not a performance target.

### 4. Baccouche, Garcia-Zapirain, and Elmaghraby, 2022

Baccouche, A., Garcia-Zapirain, B., and Elmaghraby, A. S. (2022). An integrated framework for breast mass classification and diagnosis using stacked ensemble of residual neural networks. *Scientific Reports*, 12, 12259.

- DOI: <https://doi.org/10.1038/s41598-022-15632-6>
- Open access (CC BY 4.0): <https://www.nature.com/articles/s41598-022-15632-6>
- Relevance: Example of a full detection-segmentation-classification pipeline. We take the structure, not the headline scores, which used a random image-level split.

### 5. Prinzi et al., 2024

Prinzi, F., Insalaco, M., Orlando, A., Gaglio, S., and Vitabile, S. (2024). A Yolo-Based Model for Breast Cancer Detection in Mammograms. *Cognitive Computation*, 16, 107-120.

- DOI: <https://doi.org/10.1007/s12559-023-10189-6>
- Open access (CC BY 4.0): <https://link.springer.com/article/10.1007/s12559-023-10189-6>
- Relevance: YOLOv5s at 640x640 with optional CLAHE, and Eigen-CAM as a detector explanation. Second source for mAP@0.5 around 0.50 on CBIS-DDSM.

### 6. Pesapane et al., 2026

Pesapane, F., Rotili, A., Penco, S., Dominelli, V., Priolo, F., Marinucci, I., Nicosia, L., Grasso, R., Pravettoni, G., and Cassano, E. (2026). Explainable Artificial Intelligence in Mammography: A Systematic Review of Methods, Evaluation Practices, and Clinical Readiness. *Diagnostics*, 16(9), 1412.

- DOI: <https://doi.org/10.3390/diagnostics16091412>
- Open access (CC BY 4.0): <https://www.mdpi.com/2075-4418/16/9/1412>
- Relevance: Defines how we evaluate explanations (Tier 2, Pointing Game and related quantitative checks). Visual heatmaps alone are not enough.

## Method and dataset references

- Lee, R. S., Gimenez, F., Hoogi, A., Miyake, K. K., Gorovoy, M., and Rubin, D. L. (2017). A curated mammography data set for use in computer-aided detection and diagnosis research. *Scientific Data*, 4, 170177. DOI: <https://doi.org/10.1038/sdata.2017.177>. Open access: <https://www.nature.com/articles/sdata2017177>
- Sawyer Lee, R., Gimenez, F., Hoogi, A., Miyake, K. K., Gorovoy, M., and Rubin, D. L. (2016). Curated Breast Imaging Subset of DDSM (CBIS-DDSM) [dataset]. The Cancer Imaging Archive. DOI: <https://doi.org/10.7937/K9/TCIA.2016.7O02S9CY>. Collection page: <https://www.cancerimagingarchive.net/collection/cbis-ddsm/>
- Selvaraju, R. R., Cogswell, M., Das, A., Vedantam, R., Parikh, D., and Batra, D. (2017). Grad-CAM: Visual Explanations from Deep Networks via Gradient-Based Localization. In *ICCV 2017*, 618-626. DOI: <https://doi.org/10.1109/ICCV.2017.74>. Author preprint: <https://arxiv.org/abs/1610.02391>
- He, K., Zhang, X., Ren, S., and Sun, J. (2016). Deep Residual Learning for Image Recognition. In *CVPR 2016*, 770-778. DOI: <https://doi.org/10.1109/CVPR.2016.90>. Author preprint: <https://arxiv.org/abs/1512.03385>
- Jocher, G., and contributors. Ultralytics YOLOv5. GitHub: <https://github.com/ultralytics/yolov5>
- Nguyen, H. T., Nguyen, H. Q., Pham, H. H., Lam, K., Le, L. T., Dao, M., and Vu, V. (2023). VinDr-Mammo: A large-scale benchmark dataset for computer-aided diagnosis in full-field digital mammography. *Scientific Data*, 10, 277. DOI: <https://doi.org/10.1038/s41597-023-02100-7>. Open access: <https://www.nature.com/articles/s41597-023-02100-7>
- Moreira, I. C., Amaral, I., Domingues, I., Cardoso, A., Cardoso, M. J., and Cardoso, J. S. (2012). INbreast: toward a full-field digital mammographic database. *Academic Radiology*, 19(2), 236-248. DOI: <https://doi.org/10.1016/j.acra.2011.09.014>
