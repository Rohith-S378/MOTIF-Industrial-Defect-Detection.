# CSDD visual baseline

## Status

The CSDD YOLO baseline is complete as a Kaggle training pilot. Final test-set
metrics should be regenerated because the retained result log is not enough to
present a fully independent benchmark.

## Dataset

CSDD means Casting Surface Defect Dataset.

Prepared dataset:

- 5,354 training images.
- 1,336 validation images.
- 1,682 test images.
- 71,945 total annotation rows in the prepared label files.
- Three classes:
  - `0`: Scratch
  - `1`: Spot
  - `2`: Rust

The prepared images were sampled in the available local data at 1969x1969
pixels. The effective Ultralytics training resolution was 1824 pixels.

## Source and access

- Publication: *CSDD: A Benchmark Dataset for Casting Surface Defect Detection
  and Segmentation*
- DOI: `10.1109/JAS.2025.125228`
- The dataset was obtained by direct contact with the authors and through the
  Google Drive links recorded in [dataset sources](../../docs/dataset-sources.md).
- It was uploaded to a Kaggle account as a private or non-public project dataset.

No explicit dataset license was supplied. The repository does not claim CSDD is
openly licensed.

## Kaggle preparation

The original CSDD notebook:

1. Installs Ultralytics.
2. Creates `/kaggle/working/data.yaml`.
3. Restores a previous checkpoint directory.
4. Verifies the restored checkpoint.
5. Calls `YOLO(...).train(resume=True)`.

The Kaggle data path used in the notebook was:

```text
/kaggle/input/datasets/r0onzz/csdd-yolo-sliced/CSDD_yolo_sliced
```

The YOLO data configuration contains:

```yaml
train: images/train
val: images/val
test: images/test

nc: 3
names: ['Scratch', 'Spot', 'Rust']
```

The repository copy is [data.yaml](../../CSDD/CSDD_yolo_sliced/data.yaml).

## Training run

Preserved configuration:

- Model: checkpoint-resumed YOLO.
- Epoch configuration: 100.
- Batch size: 8.
- Resolution: 1824.
- Seed: 42.
- Deterministic mode: enabled.
- Device: Kaggle `0,1`.
- Workers: 4.
- Patience: 20.
- AMP: enabled.
- Mosaic: 1.0.
- Close mosaic: 10.
- Resume: last checkpoint.

The run log contains 57 recorded epochs in the retained CSV. It was resumed
from epoch 58 according to the notebook output. The CSV therefore should not
be described as a complete 100-row from-scratch run.

Available metrics from epoch 57 in the retained run:

- Precision: 73.755%.
- Recall: 70.516%.
- mAP50: 77.205%.
- mAP50-95: 54.293%.

Available artifacts:

- [Original Kaggle notebook](../../CSDD/quadrant-1824-run.ipynb)
- [Training arguments](../../CSDD/quadrant-1824/quadrant_1824_run/args.yaml)
- [Training results](../../CSDD/quadrant-1824/quadrant_1824_run/results.csv)
- [Best checkpoint](../../CSDD/quadrant-1824/quadrant_1824_run/weights/best.pt)
- [Last checkpoint](../../CSDD/quadrant-1824/quadrant_1824_run/weights/last.pt)

## Missing benchmark deliverables

- Independent test-set evaluation command and report.
- Per-class precision and recall.
- Per-class AP50 and AP50-95.
- Test prediction JSON.
- Failure-case examples.
- Exported ONNX/TorchScript model.
- Package and hardware snapshot separate from notebook output.

