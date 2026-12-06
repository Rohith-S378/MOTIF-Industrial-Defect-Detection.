# NEU-DET visual baseline

## Status

The NEU-DET YOLO baseline completed a Kaggle training pilot. The original
preparation and training notebook is preserved.

## Dataset

Prepared dataset:

- 1,504 training images.
- 266 validation images.
- 30 test images.
- Six classes:
  - `crazing`
  - `inclusion`
  - `patches`
  - `pitted_surface`
  - `rolled-in_scale`
  - `scratches`

## Source and access

- Source repository:
  <https://github.com/siddhartamukherjee/NEU-DET-Steel-Surface-Defect-Detection/tree/master>
- The original dataset was downloaded locally.
- It was uploaded to Kaggle as a private project dataset.

The team has research-use permission for this project. The exact upstream
dataset redistribution license has not been confirmed and must not be inferred
from the source repository.

## Data preparation

The original notebook:

1. Reads Pascal VOC XML annotations.
2. Discovers six class names.
3. Converts bounding boxes to YOLO normalized coordinates.
4. Uses `Validation_Images` and `Validation_Annotations` as the test split.
5. Randomly shuffles the remaining XML files using seed 42.
6. Uses 85% for training and 15% for validation.

Observed split result:

- Training XML files: 1,504.
- Validation XML files: 266.
- Test XML files: 30.

The notebook reports removal of three duplicate labels during cache
preparation:

- `crazing_120.jpg`
- `inclusion_62.jpg`
- `patches_198.jpg`

## YOLO data configuration

```yaml
path: /kaggle/working/neu_yolo
train: images/train
val: images/val
test: images/test

nc: 6
names: ['crazing', 'inclusion', 'patches', 'pitted_surface', 'rolled-in_scale', 'scratches']
```

The repository copy is [data.yaml](../../NEU-DET/results/neu_yolo/data.yaml).

## Training run

Preserved configuration:

- Model: YOLOv8n.
- Epochs: 150.
- Batch size: 64.
- Resolution: 640.
- Seed: 42.
- Patience: 30.
- Workers: 8.
- Device: Kaggle `0,1`.
- AMP: enabled.
- Resume: false.
- Optimizer: automatically selected by Ultralytics.
- AdamW learning rate selected in the run: 0.001.

Final recorded validation metrics:

- Precision: 70.530%.
- Recall: 71.915%.
- mAP50: 73.538%.
- mAP50-95: 42.608%.

Available artifacts:

- [Original Kaggle notebook](../../NEU-DET/neu-det1.ipynb)
- [Training arguments](../../NEU-DET/results/stirs_runs/neu_pilot/args.yaml)
- [Training results](../../NEU-DET/results/stirs_runs/neu_pilot/results.csv)
- [Best checkpoint](../../NEU-DET/results/stirs_runs/neu_pilot/weights/best.pt)
- [Last checkpoint](../../NEU-DET/results/stirs_runs/neu_pilot/weights/last.pt)
- [Pilot result archive](../../NEU-DET/results/neu_pilot_final.zip)

## Missing benchmark deliverables

- Independent test-set evaluation command and report.
- Per-class precision and recall.
- Per-class AP50 and AP50-95.
- Test prediction JSON.
- Independent export and latency report.
- Dataset license confirmation.

