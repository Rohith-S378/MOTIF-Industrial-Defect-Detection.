# MOTIF-Industrial-Defect-Detection

MOTIF is a three-stage Kaggle-based research repository for industrial defect
detection. It combines verified visual baselines, a preliminary audio-video
fusion study, and a future real-world acoustic implementation.

This repository is a research record. A validated pilot or proposal must not
be presented as a completed production system.

## Research stages

### Stage 1 - Visual baselines

**Status: completed pilot baselines; reproducibility packaging pending**

The visual stage evaluates industrial surface-defect detection using YOLO:

- CSDD: casting surface defects.
- NEU-DET: steel surface defects.

The visual work is based on two independently prepared YOLO datasets and two
Kaggle training notebooks. It establishes visual encoders and benchmark
performance before any acoustic or multimodal implementation.

### Stage 2 - THERNESS audio-video proof of concept

**Status: completed one-fold pilot; scientific validation incomplete**

The THERNESS stage compares:

- Audio-only classification.
- Video-only classification.
- Feature concatenation.
- Bidirectional cross-attention.
- Vanilla gated cross-attention.
- Reliability-aware gated cross-attention.

The current pilot used seed 42 and outer fold 1. It is a pilot, not a
cross-fold or cross-seed validation result.

Reliability-aware gated cross-attention has not been fully verified. In
particular, the recorded audio reliability estimate shows a direction problem
and no claim of reliability-tracking improvement has been established.

### Stage 3 - Real casting acoustic system

**Status: proposed; not implemented**

Stage 3 covers the future collection and synchronized use of real casting
visual and acoustic data. Acoustic dataset acquisition was not completed.
Consequently, this repository does not contain a validated acoustic-only model,
a physical prototype, or field evidence.

## Repository contents

```text
README.md
PROJECT_STATUS.md
LICENSE
CITATION.cff
.gitignore
CONTRIBUTING.md
DATA_POLICY.md
AV-therness/
CSDD/
NEU-DET/
configs/
datasets/
docs/
scripts/
requirements-*.txt
```

The repository does not contain raw CSDD, NEU-DET, or THERNESS datasets.
Prepared results and small summary artifacts may be included only when they
do not redistribute restricted or large datasets.

## Dataset sources

| Dataset | Use | Source | Data licensing |
|---|---|---|---|
| CSDD | Casting surface-defect visual baseline | IEEE/CAA JAS and project-author dataset delivery | No explicit dataset license supplied |
| NEU-DET | Steel surface-defect visual baseline | GitHub source repository and Kaggle private copy | Research use; repository rights require confirmation |
| THERNESS | Audio-video multimodal pilot | [Hugging Face H4R/therness](https://huggingface.co/datasets/H4R/therness) | Dataset terms and license must be checked at the source |

See [dataset sources](docs/dataset-sources.md) for exact links and uncertainty
notes.

## Experimental environment

All major experiments were run in Kaggle notebooks using the Kaggle official
Linux environment and Kaggle T4 GPU resources.

Recorded package versions differ between runs. Package versions are not
invented; see [Kaggle environment notes](docs/kaggle-environment.md).

## Current result summary

### CSDD visual baseline

The CSDD YOLO run contains a preserved checkpoint and 57 recorded epochs in
the saved `results.csv`. The run configuration is configured for 100 epochs
and resumed from a checkpoint.

The retained CSV is a resumed checkpoint log with 57 recorded epochs.
The epoch-57 saved metrics are approximately:

- Precision: 73.8%.
- Recall: 70.5%.
- mAP50: 77.2%.
- mAP50-95: 54.3%.

These values describe epoch 57 of the preserved run log and must be
regenerated from the test split before being reused as a final benchmark.

### NEU-DET visual baseline

The NEU-DET YOLOv8n pilot completed 150 epochs with 1,504 training images,
266 validation images, and 30 test images.

The available final metrics are approximately:

- Precision: 70.53%.
- Recall: 71.92%.
- mAP50: 73.54%.
- mAP50-95: 42.61%.

### THERNESS multimodal pilot

The preliminary six-arm pilot used 1,410 recordings and reported:

- Ordinary cross-attention as the strongest arm in that one fold.
- Vanilla gated cross-attention as the second attention-based arm.
- Reliability-aware gated cross-attention below ordinary cross-attention.

These results do not establish generalization across folds or seeds.

## Repository limits

Do not commit:

- Raw CSDD, NEU-DET, or THERNESS datasets.
- Kaggle caches or feature caches.
- FLAC or AVI media.
- `.venv/`, virtual environments, or local environment metadata.
- Kaggle or Hugging Face credentials.
- Private dataset upload credentials.

## Running the work

The repository is primarily a preservation and documentation layer for Kaggle
experiments. Raw data should be uploaded to Kaggle as a separate private or
source-authorized dataset. The original notebooks should be used in Kaggle
without moving their data paths unless a portable script is added and verified.

See:

- [Project status](PROJECT_STATUS.md)
- [Three-stage methodology](docs/three-stage-methodology.md)
- [Dataset sources](docs/dataset-sources.md)
- [Kaggle environment](docs/kaggle-environment.md)
