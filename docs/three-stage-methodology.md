# Three-stage research methodology

## Stage 1: Visual defect baselines

### Objective

Establish visual object-detection baselines for industrial surface defects.

### CSDD

CSDD is the casting-defect visual dataset. The prepared local data contains:

- 5,354 training images.
- 1,336 validation images.
- 1,682 test images.
- Three classes: `Scratch`, `Spot`, and `Rust`.

The CSDD training notebook uses YOLO object detection with a resumed
checkpoint and a 1824-pixel training resolution.

### NEU-DET

NEU-DET is the steel-surface visual dataset. The prepared local data contains:

- 1,504 training images.
- 266 validation images.
- 30 test images.
- Six classes: `crazing`, `inclusion`, `patches`, `pitted_surface`,
  `rolled-in_scale`, and `scratches`.

The NEU-DET original Kaggle notebook:

1. Reads Pascal VOC XML annotations.
2. Converts them to YOLO text labels.
3. Uses repository-provided validation annotations as the test split.
4. Randomly splits the remaining pool 85% train and 15% validation using
   seed 42.
5. Trains YOLOv8n for 150 epochs at 640-pixel resolution.

### Stage 1 completion criteria

- Portable Kaggle or local setup instructions.
- Reproducible test-set evaluation.
- Per-class precision, recall, AP50, and AP50-95.
- Confusion matrices and failure cases.
- Explicit checkpoint and software provenance.
- One selected visual model or a justified ensemble policy.

## Stage 2: THERNESS multimodal proof of concept

### Objective

Determine whether audio and video fusion improves weld-defect classification
and whether learned gating or reliability supervision provides robustness.

### Experimental arms

1. Audio-only.
2. Video-only.
3. Feature concatenation.
4. Bidirectional cross-attention.
5. Vanilla gated cross-attention.
6. Reliability-aware gated cross-attention.

### Pilot protocol

The current pilot used:

- Seed 42.
- Outer fold 1.
- 1,410 recordings.
- 111 configuration groups.
- Six classes: `00`, `01`, `02`, `07`, `08`, and `11`.
- 1,127 outer-training recordings.
- 283 outer-test recordings.

The outer split and inner epoch-selection split were designed to remain
configuration-group disjoint.

### Reliability-aware limitation

RA-GCA is an incomplete scientific result. Synthetic corruption severity is
used as a quality target, but the reliability-estimator direction and gate
behavior require further verification.

The repository must describe RA-GCA as:

- Implemented.
- Evaluated in seed-42/fold-1.
- Not yet statistically or physically validated.

### Stage 2 completion criteria

- Reliability target orientation unit-tested.
- Corruption implementation unit-tested.
- Gate-off and corruption ablation included.
- All five outer folds completed.
- At least three seeds completed.
- Mean, standard deviation, and paired comparisons reported.
- Cohort exclusions reconciled.
- Precise synchronization claims separated from clip-relative fusion.

## Stage 3: Real visual-acoustic casting system

### Objective

Build a synchronized physical casting-inspection system after suitable
specimens, acoustic acquisition, and data synchronization are available.

### Required future work

- Select a visual model from Stage 1.
- Collect labelled casting images.
- Collect synchronized tap/acoustic recordings.
- Establish a defect ground-truth protocol.
- Validate acoustic and sensor synchronization.
- Train and evaluate an acoustic-only baseline.
- Re-evaluate cross-attention, GCA, and RA-GCA on real data.
- Quantize and deploy the selected model.
- Measure latency, memory, and energy use.
- Conduct foundry or NDT facility validation.

### Stage 3 completion criteria

- A real paired visual-acoustic dataset.
- Verified specimen and defect labels.
- Repeatable acquisition hardware.
- Acoustic-only and visual-only baselines.
- Validated multimodal fusion.
- INT8 or hardware-specific export.
- End-to-end field and edge-latency report.

