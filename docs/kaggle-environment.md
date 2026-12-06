# Kaggle environment and provenance

## General environment

The experiments were run in Kaggle notebooks using Kaggle's official Linux
environment and T4 GPU resources. Kaggle output names the GPUs as:

- Tesla T4
- CUDA context as reported by Kaggle

Kaggle-managed package versions can change between sessions. Notebook output,
not this document, is the source of truth for each recorded run.

## CSDD environment

The preserved CSDD notebook records:

- Python: 3.12.13.
- PyTorch: 2.10.0+cu128.
- Ultralytics: 8.4.136.
- GPU: two Tesla T4 devices.
- Run: resumed checkpoint training.
- Configured epochs: 100.
- Batch size: 8.
- Resolution: 1824.
- Seed: 42.
- Two-GPU execution: device 0,1.
- AMP enabled.

The notebook installs Ultralytics on first execution and does not record a
complete dependency lock.

## NEU-DET environment

The preserved NEU-DET notebook records:

- Python: 3.12.13.
- PyTorch: 2.10.0+cu128.
- Ultralytics: 8.4.142.
- GPU: two Tesla T4 devices.
- YOLOv8n pretrained model.
- Epochs: 150.
- Batch size: 64.
- Resolution: 640.
- Seed: 42.
- Patience: 30.
- Worker count: 8.
- Two-GPU execution: device 0,1.
- AMP enabled.

The notebook removes duplicate labels reported during cache preparation.

## THERNESS environment

The recorded pilot notebook records:

- Python: 3.13.16.
- PyTorch: 2.11.0+cu130.
- NumPy: 2.1.3.
- Pandas: 2.3.3.
- librosa: 0.11.0.
- OpenCV: 4.14.0.
- CUDA available.
- GPU: one recorded Tesla T4.

Only packages explicitly reported in notebook output or source imports are
listed here. This is not a complete dependency lock.

## Reproduction status

The following are sufficient for package direction but not yet a complete
dependency lock:

- CSDD: Ultralytics 8.4.136.
- NEU-DET: Ultralytics 8.4.142.
- THERNESS: PyTorch 2.11.0+cu130 and the recorded scientific packages.

Before future Kaggle runs, a complete package list should be generated with:

```python
import importlib.metadata
for package in sorted(
    ("ultralytics", "torch", "torchvision", "numpy", "pandas",
     "opencv-python", "librosa", "soundfile", "scikit-learn")
):
    try:
        print(package, importlib.metadata.version(package))
    except importlib.metadata.PackageNotFoundError:
        pass
```
