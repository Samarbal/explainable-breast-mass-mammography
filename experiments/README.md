# Experiments

YAML configs for training runs live in `configs/`. When you start a run, copy the config, give it a dated name, and keep the seed, data split, and metric files together so the run can be repeated.

Suggested pattern:

```
experiments/configs/yolov5_mass.yaml
experiments/configs/classifier.yaml
results/<date>_<experiment-name>/
```

Record: seed, git commit, config path, official split plus validation seed, and hardware. Do not commit large logs or weights.
