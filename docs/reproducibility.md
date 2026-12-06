# Reproducibility guide

## Stage 1: CSDD

### Kaggle data

The Kaggle data source used in the notebook is:

```text
/kaggle/input/datasets/r0onzz/csdd-yolo-sliced/CSDD_yolo_sliced
```

The notebook restores a checkpoint and resumes training. Package versions
recorded in the output:

- Python: 3.12.13.
- PyTorch: 2.10.0+cu128.
- Ultralytics: 8.4.136.
- Kaggle two-T4 setting.

Use [CSDD README](../CSDD/README.md) for the preparation and evaluation
commands.

## Stage 1: NEU-DET

### Kaggle data

The Kaggle data source used in the notebook is:

```text
/kaggle/input/datasets/r0onzz/neu-det
```

Package versions recorded in the output:

- Python: 3.12.13.
- PyTorch: 2.10.0+cu128.
- Ultralytics: 8.4.142.
- Kaggle two-T4 setting.

The original test split is the repository-provided validation data.
The remaining data is randomly split 85% train and 15% validation using
seed 42.

Use [NEU-DET README](../NEU-DET/README.md) for preparation and evaluation.

## Stage 2: THERNESS

The preserved notebook is the source of truth for the pilot implementation.
It requires a frozen Kaggle manifest and raw THERNESS media that are not
committed to this repository.

Recorded implementation environment:

- Python: 3.13.16.
- PyTorch: 2.11.0+cu130.
- NumPy: 2.1.3.
- Pandas: 2.3.3.
- librosa: 0.11.0.
- OpenCV: 4.14.0.
- One recorded Kaggle Tesla T4.

The pilot uses seed 42 and outer fold 1 in the recorded artifact set.

## Repository validation

Run locally:

```powershell
python scripts/validate_repository.py
python AV-therness/validate_therness_artifacts.py
python -m compileall CSDD NEU-DET AV-therness scripts
```

The repository validator and THERNESS validator do not require raw datasets.

## Reproducing Kaggle package snapshots

At the start of any Kaggle notebook, record:

```python
import platform
import importlib.metadata
import torch

print("Python:", platform.python_version())
print("PyTorch:", torch.__version__)
print("CUDA:", torch.version.cuda)

for package in (
    "ultralytics",
    "numpy",
    "pandas",
    "opencv-python",
    "librosa",
    "soundfile",
    "scikit-learn",
):
    try:
        print(package, importlib.metadata.version(package))
    except importlib.metadata.PackageNotFoundError:
        pass
```
