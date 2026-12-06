# NEU-DET scripts and data preparation

## Kaggle dataset preparation

The original notebook:

1. Reads `/kaggle/input/datasets/r0onzz/neu-det`.
2. Reads XML annotations from `ANNOTATIONS`.
3. Converts annotation bounding boxes to YOLO normalized coordinates.
4. Uses `Validation_Images` and `Validation_Annotations` as test data.
5. Splits the remaining data 85% train and 15% validation using seed 42.

The source-repository link is recorded in
[dataset sources](../docs/dataset-sources.md).

## Preserved data

- 1,504 training images.
- 266 validation images.
- 30 test images.
- Six classes:
  - crazing
  - inclusion
  - patches
  - pitted_surface
  - rolled-in_scale
  - scratches

## Preparation command

Use the source dataset folder that contains `ANNOTATIONS`, `IMAGES`,
`Validation_Annotations`, and `Validation_Images`:

```powershell
python NEU-DET/prepare_neu_det.py `
  --source_root "C:/path/to/NEU-DET" `
  --out_root "C:/path/to/neu_yolo" `
  --train_fraction 0.85 `
  --seed 42
```

## Original notebook

The main source notebook is:

- [neu-det1.ipynb](neu-det1.ipynb)

The original notebook records Ultralytics 8.4.142, Python 3.12.13,
PyTorch 2.10.0+cu128, and two Kaggle Tesla T4 devices.

## Preserved run

- Training arguments: [args.yaml](results/stirs_runs/neu_pilot/args.yaml)
- Training metrics: [results.csv](results/stirs_runs/neu_pilot/results.csv)
- Best checkpoint: [best.pt](results/stirs_runs/neu_pilot/weights/best.pt)
- Last checkpoint: [last.pt](results/stirs_runs/neu_pilot/weights/last.pt)
- Result archive: [neu_pilot_final.zip](results/neu_pilot_final.zip)

## Evaluation command

After uploading or mounting the prepared NEU-DET dataset:

```powershell
python scripts/evaluate_yolo.py `
  --model "NEU-DET/results/stirs_runs/neu_pilot/weights/best.pt" `
  --data "NEU-DET/results/neu_yolo/data.yaml" `
  --split test `
  --imgsz 640 `
  --device "0" `
  --project "experiments/neu-det" `
  --name "test-evaluation"
```

This produces overall and per-class JSON/CSV reports and Ultralytics plots.

## License and redistribution

The team has research-use permission, but the repository does not claim that
the NEU-DET dataset has a confirmed open redistribution license.
