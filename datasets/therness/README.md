# THERNESS multimodal pilot

## Status

This stage is a preliminary, one-seed, one-fold audio-video fusion pilot.
It is not a completed generalization or reliability study.

## Dataset

Source:

- <https://huggingface.co/datasets/H4R/therness>

The pilot used 1,410 recordings in 111 configuration groups and six weld
quality classes:

- `00`
- `01`
- `02`
- `07`
- `08`
- `11`

Media inputs were:

- FLAC-derived audio.
- AVI-derived video.

The experiment explicitly excluded sensor CSV files as classifier inputs.

## Experimental arms

1. Audio-only.
2. Video-only.
3. Feature concatenation.
4. Ordinary bidirectional cross-attention.
5. Vanilla gated cross-attention.
6. Reliability-aware gated cross-attention.

## Fixed preprocessing

### Audio

- Sample rate: 16 kHz.
- Mono.
- 96 Mel bins.
- FFT size: 1024.
- Hop length: 256.
- Frequency range: 20-8000 Hz.
- 96 temporal tokens.
- Natural-log Mel power.
- Per-Mel mean and standard deviation fitted only from the relevant training
  partition.

### Video

- 96 uniformly sampled frames.
- Grayscale.
- 96x154 frame shape.
- Fixed uint8-to-[0,1] scaling.

## Pilot protocol

- Seed: 42.
- Outer folds available: 1-5.
- Outer folds completed: 1.
- Outer train: 1,127 recordings.
- Outer test: 283 recordings.
- Inner train: 875 recordings.
- Inner validation: 252 recordings.
- Model class weights: derived from inner or outer training class counts.
- Training epochs: up to 12.
- Patience: 3 inner-validation epochs.
- Reliability loss weight: 0.20.

## Current pilot results

Available clean held-out macro-F1 values:

| Arm | Macro-F1 |
|---|---:|
| Audio-only | 81.26% |
| Video-only | 77.14% |
| Concatenation | 86.29% |
| Cross-attention | 97.77% |
| Vanilla GCA | 91.57% |
| Reliability-aware GCA | 86.72% |

Ordinary cross-attention was strongest in this one fold.

## Reliability-aware limitation

The reliability-aware pilot is not verified:

- The audio reliability correlation was `-0.941`.
- The video reliability correlation was `+0.986`.
- The gate behavior may reflect an inverted or poorly calibrated target.
- The implementation needs unit tests and controlled clean/corrupt cases.

No result claim should describe RA-GCA as more robust than the tested
alternatives.

## Synchronization limitation

The 96 audio and 96 video temporal tokens are clip-relative representations.
The pilot does not establish precise timestamp alignment or universal physical
event synchronization between the source media.

The separate media-boundary audit did not establish a reliable universal
CSV anchor. It should be documented as an audit, not as proven event alignment.

## Available artifacts

- [Pilot notebook](../../AV-therness/thernesse0-e1.ipynb)
- [Preprocessing configuration](../../AV-therness/therness_multimodal_reliability_aware_gca/preprocessing_config.json)
- [Protocol audit](../../AV-therness/therness_multimodal_reliability_aware_gca/protocol_audit.json)
- [Research dossier](../../AV-therness/therness_research_documentation.md)
- [Fold metrics](../../AV-therness/therness_multimodal_reliability_aware_gca/fold_metrics_by_arm.csv)
- [Robustness metrics](../../AV-therness/therness_multimodal_reliability_aware_gca/robustness_metrics.csv)
- [Reliability tracking](../../AV-therness/therness_multimodal_reliability_aware_gca/ragca_reliability_tracking.csv)
- [Alignment audit](../../AV-therness/video_csv_two_boundary_audit/audit_report.md)

