# Contributing

This is a private three-person project. Keep the history readable, and keep large or restricted files out of git.

## Branches

- `main` is the default branch. Do not force-push it.
- Do your work on a short-lived branch, then open a pull request or merge after a teammate has looked at it.
- Branch names: `initials/topic`, for example `sb/data-manifest`, `at/yolo-config`, `mq/gradcam-metrics`.

## Commit messages

Write in the imperative, in English, and say what changed and why if it is not obvious.

```
Add patient-level split script

Keep official test patients fixed and draw validation
only from official train patients.
```

Good prefixes when useful: `Add`, `Fix`, `Update`, `Remove`, `Docs`. One logical change per commit. Do not commit generated notebooks outputs, images, or weights "just in case".

## What not to commit

- DICOM or image files (`.dcm`, `.png`, `.jpg`, and the contents of `data/raw`, `data/interim`, `data/processed`)
- Model weights (`.pt`, `.pth`, `.ckpt`, `.onnx`)
- VinDr-Mammo or INbreast files (no redistribution)
- Secrets, API keys, or signed data-use agreements
- The large TCIA downloads

Metadata CSVs, manifests, and patient split tables are fine.

## Code notes

- Split and evaluate by CSV `patient_id`, never by DICOM Patient ID.
- Fix random seeds in training scripts and record them in the experiment config.
- Do not treat placeholder modules in `src/` as working results.
- If you add a dependency, put it in `requirements.txt` and mention it in the PR.
