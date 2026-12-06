# Project status

Last reviewed: 2026-12-06

## Status vocabulary

- **Validated**: preserved, independently rerunnable evidence.
- **Completed pilot**: implemented and measured, but limited in scope.
- **Incomplete**: the implementation exists but missing evidence or validation.
- **Proposed**: planned in the project proposal, not implemented.
- **Blocked**: implementation depends on unavailable data or access.

## Stage status

| Work package | Status | Evidence |
|---|---|---|
| CSDD YOLO dataset preparation | Completed | YOLO images, labels, and `data.yaml` |
| CSDD YOLO training pilot | Completed pilot | Notebook, run config, logs, and checkpoints |
| CSDD test-set benchmark | Incomplete | Final test metrics must be reproduced |
| NEU-DET YOLO dataset preparation | Completed | YOLO images, labels, and `data.yaml` |
| NEU-DET YOLO training | Completed pilot | Notebook, run config, logs, and checkpoints |
| NEU-DET test-set benchmark | Incomplete | Test metrics and per-class report must be finalized |
| THERNESS dataset audit | Completed pilot | Manifests and integrity/audit artifacts |
| THERNESS audio-only baseline | Completed pilot | One-fold seed-42 checkpoint and metrics |
| THERNESS video-only baseline | Completed pilot | One-fold seed-42 checkpoint and metrics |
| THERNESS concatenation | Completed pilot | One-fold seed-42 checkpoint and metrics |
| THERNESS cross-attention | Completed pilot | One-fold seed-42 checkpoint and metrics |
| THERNESS vanilla GCA | Completed pilot | One-fold seed-42 checkpoint and metrics |
| THERNESS reliability-aware GCA | Incomplete | Implementation exists but reliability targets need verification |
| THERNESS five-fold study | Not completed | Repository run artifacts cover only seed 42, fold 1 |
| THERNESS multi-seed study | Not completed | Only seed 42 is recorded |
| Precise THERNESS media synchronization | Incomplete | Joint human-validated alignment is not established |
| Real casting acoustic dataset | Blocked | Suitable synchronized casting acoustic data is unavailable |
| Acoustic-only casting baseline | Not implemented | No physical dataset or trained model |
| Optimal Transport implementation | Proposed | No verified project implementation is present |
| Edge prototype | Proposed | No hardware software or deployed prototype exists |

## Scientific claims allowed now

The repository may currently claim:

- CSDD and NEU-DET YOLO training experiments were completed.
- The THERNESS one-fold, seed-42 pilot used six experimental arms.
- All fusion arms exceeded the best unimodal result in that one pilot fold.
- Ordinary cross-attention was strongest in that pilot.
- The RA-GCA reliability supervision result is not scientifically established.

The repository must not currently claim:

- CSDD or NEU-DET test-set superiority across seeds.
- Cross-attention generalization across unseen configurations.
- RA-GCA robustness superiority.
- Calibrated modality reliability.
- Precise audio-video synchronization.
- Completion of a casting acoustic system.
- Completion of the proposed Optimal Transport system.
- A validated edge-deployed prototype.
