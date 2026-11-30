# Notebooks

Use notebooks for audits, plots, and one-off checks. Put reusable logic in `src/` or `scripts/`.

## Naming

```
YYYYMMDD_initials_short-topic.ipynb
```

Examples:

- `20261201_sb_mask-audit.ipynb`
- `20261215_at_yolo-error-cases.ipynb`
- `20270110_mq_gradcam-failures.ipynb`

Initials: `sb` Samar Balousha, `at` Abeer Turk, `mq` Marah Qandeel.

Clear outputs before committing if they contain images of patients or large arrays. Do not store DICOM files next to the notebook.
