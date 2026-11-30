# Downloading CBIS-DDSM mass images

The official images are DICOM files on The Cancer Imaging Archive. The full collection is about 163.51 GB. You only need the **mass** full mammograms and the **mass** ROI / cropped images, for both the official train and test splits. Skip the calcification manifests.

Collection page: <https://www.cancerimagingarchive.net/collection/cbis-ddsm/>

## 1. Install the TCIA / NBIA Data Retriever

TCIA uses the NBIA Data Retriever to open `.tcia` manifest files.

- Download page: <https://wiki.cancerimagingarchive.net/display/NBIA/Downloading+TCIA+Images>
- Available for Windows, macOS, and Linux. On Linux you can install the provided package and then open a `.tcia` file (or run the retriever from the command line if you prefer).

You will be asked to accept the TCIA terms. CBIS-DDSM itself is CC BY 3.0.

## 2. Download only these four manifests

From the "subset download" list on the collection page:

| Content | Manifest file (official name, typo included) |
| ------- | -------------------------------------------- |
| Mass training, full mammograms | `Mass-Training_full_mammogram_images_1-doiJNLP-wv6aeYDn.tcia` |
| Mass training, ROI masks and cropped images | `Mass-Training_ROI-mask_and_crpped_images_1-doiJNLP-07gmVj4b.tcia` |
| Mass test, full mammograms | `Mass-Test_full_mammogram_images-doiJNLP-6ccCrb8t.tcia` |
| Mass test, ROI masks and cropped images | `Mass-Test_ROI-mask_and_crpped_images-doiJNLP-SmEOyQFn.tcia` |

Point the retriever at a folder under `data/raw/`, for example:

```
data/raw/cbis-ddsm/mass-train-full/
data/raw/cbis-ddsm/mass-train-roi/
data/raw/cbis-ddsm/mass-test-full/
data/raw/cbis-ddsm/mass-test-roi/
```

Do not add these folders to git. A download can take a long time and is easy to resume in the retriever if it drops.

## 3. Optional: Kaggle JPEGs for code prototyping

If the DICOM download is too heavy for the first week, the [awsaf49 JPEG dataset](https://www.kaggle.com/datasets/awsaf49/cbis-ddsm-breast-cancer-image-dataset) (about 5 GB) is enough to write parsers and debug plots. Keep it under `data/raw/kaggle-jpegs/` if you use it, and switch to the official DICOMs before any reported experiment.

## 4. After the files are on disk

1. Run `python scripts/build_manifest.py` if the manifest is not already present.
2. Walk the manifest paths and confirm each row has a full image and a mask. Identify masks by binary pixel content, not by file name.
3. Derive bounding boxes from the masks for the detector.
4. Write processed training files under `data/processed/`, following `data/splits/patient_splits.csv`.

If disk or bandwidth is tight, download train full images and train ROIs first, then the test set.
