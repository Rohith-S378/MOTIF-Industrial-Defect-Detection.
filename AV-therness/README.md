# THERNESS audio-video research

## Research status

THERNESS is a preliminary multimodal fusion pilot. It is not a complete
acoustic system or a final reliability-aware fusion result.

## Research question

Does combining FLAC-derived audio and AVI-derived video improve welding
defect classification, and can learned reliability information make gated
cross-attention more robust?

## Source

Dataset: <https://huggingface.co/datasets/H4R/therness>

The repository uses source links and preserved result artifacts. It does not
contain raw THERNESS media or private Hugging Face credentials.

## Experimental arms

- `audio_only`
- `video_only`
- `concat`
- `ca`
- ordinary bidirectional cross-attention
- `gca`
- vanilla gated cross-attention
- `ragca`
- reliability-aware gated cross-attention

## Pilot scope

- 1,410 recordings.
- 111 configuration groups.
- Six classes.
- Seed 42.
- Outer fold 1 completed.
- Outer fold 1 test recordings: 283.
- All four fusion arms exceeded the best unimodal arm in the clean pilot
  fold.
- Ordinary cross-attention had the strongest recorded clean macro-F1.

The pilot does not establish:

- Generalization across all folds.
- Generalization across seeds.
- RA-GCA reliability superiority.
- Calibrated real-world reliability.
- Precise physical audio/video synchronization.

## Reliability-aware gating status

RA-GCA is implemented and measured in the pilot. It is not validated.

The recorded reliability tracking output contains:

- Audio Spearman correlation: `-0.9411821050090529`.
- Video Spearman correlation: `+0.9861111111111108`.

The audio direction is suspicious and must be corrected and re-tested before
an RA-GCA superiority claim is made.

## Key source and artifact files

- Main implementation notebook:
  [thernesse0-e1.ipynb](thernesse0-e1.ipynb)
- Research dossier:
  [therness_research_documentation.md](therness_research_documentation.md)
- Preprocessing:
  [preprocessing_config.json](therness_multimodal_reliability_aware_gca/preprocessing_config.json)
- Protocol:
  [protocol_audit.json](therness_multimodal_reliability_aware_gca/protocol_audit.json)
- Fold metrics:
  [fold_metrics_by_arm.csv](therness_multimodal_reliability_aware_gca/fold_metrics_by_arm.csv)
- Robustness:
  [robustness_metrics.csv](therness_multimodal_reliability_aware_gca/robustness_metrics.csv)
- Reliability tracking:
  [ragca_reliability_tracking.csv](therness_multimodal_reliability_aware_gca/ragca_reliability_tracking.csv)
- Alignment audit:
  [audit_report.md](video_csv_two_boundary_audit/audit_report.md)

## Validation

Run:

```powershell
python AV-therness/validate_therness_artifacts.py
```

This validates required result files and the recorded pilot schema. It does
not claim that the pilot or reliability model is scientifically valid.
