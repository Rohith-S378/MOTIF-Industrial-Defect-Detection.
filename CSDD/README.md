# CSDD scripts and data preparation

This directory contains the CSDD acquisition-independent preparation pipeline.

## Pipeline

1. Obtain CSDD through the source-authorized acquisition links.
2. Convert semantic masks to YOLO bounding-box labels:
   `csdd_to_yolo.py`.
3. Slice full-resolution images into 2x2 overlapping quadrants:
   `quadrant_slice_dataset.py`.
4. Validate labels and draw visual overlays:
   `validate_yolo_labels.py`.
5. Train the YOLO baseline with the preserved Kaggle notebook.

## CSDD mask conversion

Run:

```powershell
python CSDD/csdd_to_yolo.py `
  --csdd_root C:/path/to/CSDD `
  --out_root C:/path/to/CSDD_yolo_labels `
  --min_area 20 `
  --splits train val test
```

Mask values are mapped as:

- `1`: Scratch, YOLO class 0.
- `2`: Spot, YOLO class 1.
- `3`: Rust, YOLO class 2.

Connected components are converted to bounding boxes. Semantic masks are not
instance-labelled, so touching or overlapping defects of the same class may
be merged into one box.

## Quadrant slicing

Run:

```powershell
python CSDD/quadrant_slice_dataset.py `
  --images_root C:/path/to/CSDD_yolo_labels/images `
  --labels_root C:/path/to/CSDD_yolo_labels/labels `
  --out_root C:/path/to/CSDD_yolo_sliced `
  --splits train val test `
  --overlap_frac 0.08 `
  --min_box_keep_frac 0.3 `
  --keep_empty_prob 0.2 `
  --seed 42
```

Output filenames preserve their source image:

```text
0001_tl.jpg
0001_tr.jpg
0001_bl.jpg
0001_br.jpg
```

Empty-patch subsampling is applied only to the training split. Validation and
test splits keep all empty quadrants.

## Visual validation

Run:

```powershell
python CSDD/validate_yolo_labels.py `
  --img_dir C:/path/to/CSDD/img/train `
  --label_dir C:/path/to/CSDD_yolo_labels/labels/train `
  --out_dir C:/path/to/CSDD_validation_overlays `
  --num_samples 20 `
  --seed 42
```

Image width and height are inferred from the first source image unless explicitly
provided with `--img_w` and `--img_h`.

## Kaggle training

The executed Kaggle notebook is:

- [quadrant-1824-run.ipynb](quadrant-1824-run.ipynb)

It restores a previous checkpoint and resumes Ultralytics training. The
preserved run settings are in:

- [Kaggle configuration](quadrant-1824/quadrant_1824_run/args.yaml)
- [Training results](quadrant-1824/quadrant_1824_run/results.csv)

## Test evaluation command

After the Kaggle or local YOLO dataset is available:

```powershell
python scripts/evaluate_yolo.py `
  --model "CSDD/quadrant-1824/quadrant_1824_run/weights/best.pt" `
  --data "CSDD/CSDD_yolo_sliced/data.yaml" `
  --split test `
  --imgsz 1824 `
  --device "0" `
  --project "experiments/csdd" `
  --name "test-evaluation"
```
