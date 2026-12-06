# THERNESS Multimodal Welding Research — Complete Working Research Dossier

**Document status:** Consolidated research record, built from prior conversation memory and the uploaded `results (2)(1).zip` archive.  
**Last consolidated:** 4 December 2026  
**Research dataset:** Hugging Face `H4R/therness`  
**Primary question:** Does gated cross-attention improve multimodal welding-defect classification over feature concatenation and ordinary cross-attention, and can reliability-aware gating make the fusion model more selective and robust when one or both modalities are degraded?

---

## 0. How to read this document

This is a research log, not a claim that every experiment is complete. To avoid mixing remembered discussion with verified outputs, entries are tagged:

- **[ARTIFACT-VERIFIED]** — directly supported by a file in the uploaded `results (2)(1).zip`.
- **[CONVERSATION-RECORDED]** — retained from earlier conversations/context, but the original artifact is not currently available for reinspection.
- **[INTERPRETATION]** — a reasoned interpretation of recorded results, not itself a raw measurement.
- **[OPEN / UNVERIFIED]** — information that must be checked against the original notebook, logs, or another results archive.

The uploaded ZIP contains two different result families:
1. A six-arm multimodal pilot under `results/therness_multimodal_reliability_aware_gca/`.
2. A separate earlier audio-only seven-class experiment at the ZIP root under `results/`.

**Do not combine the metrics from these two runs.** Their cohorts, class sets, and experimental questions differ.

---

# Part I — Research question and motivation

## 1. Research question: how it evolved

### 1.1 Initial framing [CONVERSATION-RECORDED; 1 November 2026]

The original idea was to compare three ways of combining two modalities for welding quality/defect classification:

1. Feature concatenation.
2. Plain attention / cross-attention.
3. Gated cross-attention.

The motivation came from multimodal robotic-welding work, including the Intel robotic-welding setup. The THERNESS dataset was selected because it provides audio and visual recordings associated with welding runs, alongside sensor CSVs and images.

The user’s central question was not simply whether multimodal learning beats unimodal learning. It was whether a model can learn **when to trust cross-modal information**, rather than always injecting it into the representation.

### 1.2 More specific reliability-aware question [CONVERSATION-RECORDED; November 2026]

The research direction became more specific:

> Can we teach a gated cross-attention mechanism to retain strong cross-attention performance while becoming more selective and resilient when input modalities are unreliable?

This led to the proposed **Reliability-Aware Gated Cross-Attention (RA-GCA)** architecture.

The intended scientific comparison is:

- Does fusion help over audio-only and video-only?
- Does ordinary cross-attention exploit complementary information better than concatenation?
- Does a learned gate improve on ordinary cross-attention?
- Does explicitly supervised modality reliability improve the gated model’s robustness under controlled modality degradation?

A key constraint was to use **audio plus exactly one visual stream**, with AVI preferred because it preserves temporal information. Sensor CSV was excluded from classifier inputs because electrical/process variables could leak class information or make it harder to isolate audio-visual fusion. Static JPG imagery remained a possible alternative, but AVI was the preferred visual modality.

---

# Part II — Dataset discovery and integrity history

## 2. Initial dataset understanding

### 2.1 Dataset-card expectations [CONVERSATION-RECORDED; 1 November 2026]

The initial dataset-card/README understanding was:

- Approximately 750 good weld runs.
- Approximately 1,580 defective weld runs.
- Approximately 2,330 labelled runs in total.
- 43 good-weld configuration folders and 80 defect-weld configuration folders.
- A separate `test_data` area with 90 test runs.
- Seven label codes: `00`, `01`, `02`, `06`, `07`, `08`, and `11`.
- Per-run media could include FLAC audio, AVI video, JPG images, and CSV sensor data.

These were the dataset’s published/initially understood counts, not the final eligible multimodal cohort.

### 2.2 Early sensor CSV timing inspection [CONVERSATION-RECORDED; 1 November 2026]

One uploaded CSV excerpt was inspected:

- 142 rows.
- Time range: `07:50:26.295` to `07:50:42.129`.
- Approximate duration: 15.83 seconds.
- Sampling was irregular, around 8.9 measurements per second.
- The associated FLAC was reported as 38 seconds.
- The run identifier appeared to be `08-17-22-0011-00`, with a likely good-weld label (`00`).
- The excerpt appeared to include pre-weld, initiation, and active-welding phases.

**Important limitation:** this did not establish full-file synchronization between CSV and audio, or between audio and video. It was an early example-level inspection only. CSV was later excluded from the classifier.

## 3. Local dataset audit and download recovery

### 3.1 First local audit [CONVERSATION-RECORDED; early November 2026]

The first local copy was inspected before a full re-download:

- 1,856 FLAC files were found.
- 61 FLAC files were zero-byte.
- 87 AVI/CSV exact pairs were found, all under the defect-weld area.
- 1,769 audio files were unmatched in that initial local view.
- This was treated as an incomplete/inconsistent local copy, not as the final dataset.

### 3.2 Hugging Face download and complete-copy audit [CONVERSATION-RECORDED; early November 2026]

The download process initially encountered:
- A missing `huggingface_hub` dependency.
- Hugging Face/Xet CAS HTTP 401 issues and rate limiting.

A later complete copy was reported at:

`C:\Users\RohithNew\Desktop\therness_hf_complete`

Reported inventory:
- 29,853 files.
- 15.74 GB.
- 273 zero-byte files.
- 1,800 `.DS_Store` / AppleDouble metadata files.
- 1,705 nonzero FLAC files.
- 1,704 nonzero AVI files.
- 1,704 exact same-folder/stem audio-video pairs.
- 1 unmatched audio key.
- All 1,705 nonzero FLAC files passed full decode.
- All 1,704 AVI files passed the reported video validation.

`ffprobe` was initially unavailable; it was later installed through a WinGet FFmpeg distribution.

These counts are retained from conversation history. The original full audit report is not currently included as a separate artifact in the ZIP inspected for this dossier.

## 4. Kaggle audit and eligible manifest

### 4.1 Kaggle raw audit [CONVERSATION-RECORDED; November 2026]

A Kaggle audit was run with:

- Input: `/kaggle/input/notebooks/r0onzz/dsdownload/therness_raw`
- Output: `/kaggle/working/therness_audit_output`

Reported audit:
- 1,705 nonzero FLAC files.
- 1,704 nonzero AVI files.
- 1,705 audio pair keys.
- 1,704 exact audio-video pairs.
- 1 unmatched/ambiguous audio key.
- 1,705 completed audio keys; 0 pending.
- All 1,705 FLAC files passed full decode.
- 1,704 AVI files passed validation; 1 was null/unavailable.
- Labelled recordings: 1,615.
- Unlabelled recordings: 90, all in `test_data`.

Reported labelled class counts at this audit stage:

| Class code | Count |
|---|---:|
| `00` | 749 |
| `01` | 264 |
| `02` | 178 |
| `06` | 89 |
| `07` | 164 |
| `08` | 85 |
| `11` | 86 |
| **Total** | **1,615** |

Reported folder breakdown:
- `defect-weld`: 820 total; class counts `01=259`, `02=169`, `06=79`, `07=158`, `08=80`, `11=75`.
- `good_weld`: 670 class-`00` recordings.
- `sampleData`: 10 class-`00` recordings.
- `test_data`: 90 unlabelled.
- `test_data2`: 115 recordings, with class counts `00=69`, `01=5`, `02=9`, `06=10`, `07=6`, `08=5`, `11=11`.

The folder totals and labelled counts are historical audit snapshots. Do not assume all folder-level recordings were eligible for the later primary manifest or multimodal run.

### 4.2 Primary manifest/preprocessing audit [CONVERSATION-RECORDED; November 2026]

A later manifest audit reported:

- 1,490 primary recordings.
- 119 configuration groups.
- Class counts:

| Class code | Count |
|---|---:|
| `00` | 670 |
| `01` | 259 |
| `02` | 169 |
| `06` | 79 |
| `07` | 158 |
| `08` | 80 |
| `11` | 75 |
| **Total** | **1,490** |

Other reported facts:
- Audio standardized to 16 kHz mono.
- 1,412 recordings were 38 seconds; 78 were 25 seconds.
- 1,489 matched audio-video pairs.
- 1 unmatched audio recording.
- No folder-label mismatches.
- No audio metadata failures.
- All 1,490 audio files fully decoded.
- All 1,489 eligible videos passed probe/full-decode checks.
- No missing primary sensor CSV was reported at the manifest-audit stage.
- 10 repeated run-ID stems / 20 rows were noted.
- Three configuration folders had no eligible manifest audio.

The primary manifest was intended to be the stable basis for the research cohort, rather than the raw dataset-card counts.

### 4.3 Exact manifest and split inside the uploaded ZIP [ARTIFACT-VERIFIED]

The uploaded archive contains `results/dataset_manifest.csv` and `results/split_manifest.csv`.

The manifest has **1,490 rows** and seven represented label codes:

| Label code | Manifest count |
|---|---:|
| `0` / `00` | 670 |
| `1` / `01` | 259 |
| `2` / `02` | 169 |
| `6` / `06` | 79 |
| `7` / `07` | 158 |
| `8` / `08` | 80 |
| `11` | 75 |
| **Total** | **1,490** |

The split manifest contains:

| Split | Recordings |
|---|---:|
| Train | 969 |
| Validation | 223 |
| Test | 298 |
| **Total** | **1,490** |

The manifest records include sample IDs, label code/name/index, source folder, configuration group/group ID, audio path, duration, sample rate, channel count, and same-stem AVI/CSV/JPG flags.

**Important:** this 1,490-row manifest/split is not the same cohort as the six-arm pilot described later. The multimodal pilot protocol reports 1,410 recordings and six classes. The reason for the 80-recording difference and exclusion of class `06` is not established by the protocol JSON alone. It must be resolved from the notebook/source code and feature-cache/eligibility logs.

---

# Part III — Experiment design decisions

## 5. Experimental comparison

### 5.1 Initial baseline design [CONVERSATION-RECORDED]

The initial planned comparison was:
- Audio-only baseline.
- Visual-only baseline.
- Concatenation.
- Plain cross-attention.
- Gated cross-attention.
- Gate-off ablation.
- Robustness checks using noisy audio and blank/degraded visual input.
- Several random seeds.
- Group-aware splitting by welding configuration.

### 5.2 Six-arm design in the uploaded pilot [ARTIFACT-VERIFIED]

The actual six arms in the uploaded pilot are:

1. `audio_only`
2. `video_only`
3. `concat`
4. `ca` — ordinary/bidirectional cross-attention
5. `gca` — vanilla gated cross-attention
6. `ragca` — reliability-aware gated cross-attention

**There is no separate `gate_off` arm in the uploaded pilot archive.** Gate-off was part of the earlier experimental plan, but it is not represented as an arm in the current six-arm result tables.

### 5.3 Data leakage and split principles [ARTIFACT-VERIFIED]

The pilot protocol audit reports:
- Group-disjoint outer split.
- Inner group-disjoint preflight across folds.
- Actual inner group splits were also disjoint.
- Outer validation was not used for gradient updates.
- Outer validation was not used for normalization.
- Audio normalization was fitted only on inner-training data for epoch selection, then refitted on the full outer-training set for the final fold model.
- Video was scaled from uint8 to `[0,1]`; BatchNorm updated only on training batches.
- Sensor CSV was not used as a classifier input.

These are positive protocol properties, but they do not make a one-fold pilot a definitive generalization result.

## 6. Audio and video preprocessing

### 6.1 Audio [ARTIFACT-VERIFIED: `preprocessing_config.json`]

- Input: FLAC-derived audio.
- Sample rate: 16,000 Hz.
- Mono.
- Log-Mel representation.
- 96 Mel bins.
- FFT size: 1,024.
- Hop length: 256.
- Frequency range: 20–8,000 Hz.
- 96 temporal tokens.
- Natural-log power.
- No per-recording max normalization.
- Per-Mel mean/std normalization fitted only on the relevant training subset.

### 6.2 Video [ARTIFACT-VERIFIED: `preprocessing_config.json`]

- Input: AVI-derived video.
- 96 frames sampled uniformly over the full clip.
- Grayscale.
- Frame size: 96 × 154.
- Fixed uint8-to-`[0,1]` scaling.
- BatchNorm updated only on training batches.

### 6.3 Temporal alignment caveat [ARTIFACT-VERIFIED]

The protocol explicitly says:

> clip-relative tokens; precise audio/video synchronization not established

The media-pair audit has 1,410 records. Example rows show 38-second audio paired with videos around 34–35 seconds. This supports treating the inputs as paired recordings with clip-relative temporal sampling, **not** as precisely synchronized frame/audio events.

The model may still learn useful clip-level complementary information, but this experiment cannot support claims that it has learned exact event-level audio-visual synchronization.

---

# Part IV — Model architecture and RA-GCA hypothesis

## 7. Fusion architectures

### 7.1 Feature concatenation (`concat`)

The unimodal encoders produce modality representations, which are concatenated and passed to the classifier. This is the straightforward fusion baseline.

### 7.2 Cross-attention (`ca`)

The intended architecture uses bidirectional cross-attention:
- Audio tokens query video tokens.
- Video tokens query audio tokens.
- Cross-modal messages are integrated into the representations before classification.

The protocol states that a common cross-attention initialization was shared between `ca`, `gca`, and `ragca`.

### 7.3 Vanilla gated cross-attention (`gca`)

A learned gate controls how much cross-modal message is injected into the query modality’s representation. The gate is intended to prevent unconditional cross-modal updates.

### 7.4 Reliability-aware gated cross-attention (`ragca`)

The RA-GCA concept adds explicit learned modality reliability estimation.

The design recorded in the pilot protocol:
- Reliability estimators predict modality reliability from modality representations.
- Reliability supervision uses known synthetic training corruption severity to derive a quality target.
- The reliability target is **not passed to the model at inference**.
- Reliability loss is MSE between predicted reliability and the synthetic-corruption-derived quality target.
- Reliability loss weight: `0.2`.
- Gate inputs include:
  - Query tokens.
  - Cross-attention message.
  - Query-modality reliability.
  - Source-modality reliability.
  - Attention confidence from normalized entropy.
  - Peak concentration from attention weights.

The intended total loss is conceptually:

\[
\mathcal{L} = \mathcal{L}_{\mathrm{classification}} +
\lambda_{\mathrm{reliability}}\mathcal{L}_{\mathrm{reliability}},
\qquad \lambda_{\mathrm{reliability}}=0.2
\]

The reliability target is a training supervision signal, not an inference-time feature. The scientific expectation is that predicted reliability should track input quality and allow the gate to reduce harmful cross-modal updates when a modality is corrupted.

### 7.5 Shared initialization [ARTIFACT-VERIFIED]

The protocol states:
- Same fold/seed modality encoder and pooling weights across arms.
- Common cross-attention initialization shared by `ca`, `gca`, and `ragca`.

This is intended to make architectural comparisons more controlled.

---

# Part V — Experiment chronology and recorded results

## 8. Earlier audio-only seven-class experiment (`E0`)

### 8.1 Context [CONVERSATION-RECORDED; 28 November 2026]

Before the six-arm pilot, an audio-only experiment was reported as completed. The ZIP includes a separate root-level audio-only result set, including:
- `results/test_metrics.json`
- `results/test_classification_report.csv`
- `results/test_confusion_matrix.png`
- `results/test_predictions.csv`
- `results/training_history.csv`
- `results/audio_7class_cnn_best.pt`
- Audio feature cache and excluded/read-failure logs.

### 8.2 Metrics [ARTIFACT-VERIFIED: `results/test_metrics.json`]

| Metric | Result |
|---|---:|
| Test accuracy | 0.781879 (78.19%) |
| Balanced accuracy | 0.825981 (82.60%) |
| Macro-F1 | 0.819304 (81.93%) |
| Weighted-F1 | 0.786622 (78.66%) |
| Macro ROC-AUC | 0.931621 |
| Macro PR-AUC | 0.827327 |
| Best epoch | 29 |
| Train / validation / test | 969 / 223 / 298 |

This is a separate seven-class audio-only result on the 1,490-row manifest/split cohort. It is **not** the same as the `audio_only` arm in the later six-arm pilot. The pilot’s audio-only Macro-F1 is 0.812645 on a different 1,410-recording/six-class cohort and a different group-fold protocol.

### 8.3 Earlier implementation context [CONVERSATION-RECORDED]

An earlier local script was named `train_audio_7class.py`, with a local working folder under `C:\Users\RohithNew\Desktop\therness` and output under `C:\Users\RohithNew\Desktop\weld_outputs`. The command recorded was:

`./.venv/Scripts/python.exe ./train_audio_7class.py`

The first attempt generated many FLAC metadata warnings (`Format not recognised`). Dataset integrity and full decoding were then prioritized before continuing model training.

The uploaded ZIP contains an audio model checkpoint and history, but this dossier has not re-run the checkpoint or independently reproduced its metrics.

## 9. Six-arm multimodal pilot

### 9.1 Run scope [ARTIFACT-VERIFIED: `protocol_audit.json`]

The current multimodal run is explicitly marked `pilot`.

- Seed: `42`.
- Outer folds completed: `1`.
- Recordings in the pilot: `1,410`.
- Configuration groups: `111`.
- Classes: `00`, `01`, `02`, `07`, `08`, `11` (six classes).
- Outer train: 1,127.
- Outer test: 283.
- Inner train: 875.
- Inner validation: 252.
- Six arms: audio-only, video-only, concat, CA, GCA, RA-GCA.

The result archive has 1,698 rows in `heldout_predictions.csv`, corresponding to 283 held-out examples × 6 arms.

### 9.2 Clean held-out results [ARTIFACT-VERIFIED: `fold_metrics_by_arm.csv`]

| Arm | Accuracy | Macro-F1 | Weighted-F1 | Balanced accuracy | Macro precision | Macro recall | Trainable parameters |
|---|---:|---:|---:|---:|---:|---:|---:|
| Audio-only | 81.98% | 81.26% | 81.34% | 81.12% | 84.93% | 81.12% | 224,007 |
| Video-only | 84.10% | 77.14% | 81.52% | 78.97% | 87.44% | 78.97% | 218,856 |
| Concat | 88.69% | 86.29% | 88.17% | 86.34% | 90.40% | 86.34% | 441,961 |
| Cross-attention (CA) | **97.53%** | **97.77%** | **97.51%** | **97.25%** | **98.39%** | **97.25%** | 706,921 |
| Gated cross-attention (GCA) | 91.87% | 91.57% | 91.86% | 91.36% | 92.73% | 91.36% | 739,947 |
| Reliability-aware GCA (RA-GCA) | 86.57% | 86.72% | 86.57% | 84.99% | 93.40% | 84.99% | 757,101 |

**Interpretation:** in this single pilot fold, CA is the strongest model. GCA beats concatenation, but RA-GCA trails both GCA and CA. These results do not establish that CA will remain best across seeds/folds.

### 9.3 Fusion gain relative to the best unimodal model [ARTIFACT-VERIFIED: `fusion_gain_vs_unimodal.csv`]

The best unimodal Macro-F1 is audio-only at 0.812645.

| Fusion arm | Macro-F1 | Gain vs best unimodal | Relative gain |
|---|---:|---:|---:|
| Concat | 0.862937 | +5.03 percentage points | +6.19% |
| CA | 0.977724 | +16.51 percentage points | +20.31% |
| GCA | 0.915744 | +10.31 percentage points | +12.69% |
| RA-GCA | 0.867188 | +5.45 percentage points | +6.71% |

All four fusion arms beat the best unimodal Macro-F1 in this fold. CA shows the largest gain.

### 9.4 Class-level behavior [ARTIFACT-VERIFIED: classification reports]

The per-class reports show that the unimodal models have different error profiles:
- Audio-only has strong class-`11` recall (0.9655) but weaker class-`02` recall (0.4483).
- Video-only has strong class-`02` recall (0.9655) but weak class-`11` recall (0.1724).

This suggests the modalities carry complementary class information in this held-out fold.

Selected fusion observations:
- CA has very high per-class F1 in this fold: class `00` 0.9779, `01` 0.9580, `02` 0.9831, `07` 0.9474, `08` 1.0000, `11` 1.0000.
- GCA has lower F1 on classes `02` (0.84) and `07` (0.8372) than CA.
- RA-GCA has class `01` F1 0.7843 (precision 0.6452, recall 1.0) and class `02` F1 0.6512 (recall 0.4828), while classes `08` and `11` are 1.0.

These class-level numbers are descriptive of the pilot test fold only.

### 9.5 Sample-level complementarity [ARTIFACT-VERIFIED: `sample_level_fusion_complementarity.csv`]

Recorded counts:
- **Concat:** 251 correct; 8 examples rescued when both unimodal models were wrong; 27 regressions relative to at least one unimodal model.
- **CA:** 276 correct; 10 rescued when both unimodal models were wrong; 4 regressions.
- **GCA:** 260 correct; 7 rescued when both unimodal models were wrong; 17 regressions.
- **RA-GCA:** 245 correct; 12 rescued when both unimodal models were wrong; 37 regressions.

Additional recorded paired-prediction summaries:
- CA preserved 30/32 audio-unique correct predictions and 38/38 video-unique correct predictions.
- GCA preserved 30/32 audio-unique and 30/38 video-unique.
- RA-GCA preserved 30/32 audio-unique and 18/38 video-unique.
- When at least one unimodal model was correct, CA was also correct on 98.5% of those cases; GCA 93.7%; RA-GCA 86.3%.
- Among examples where both unimodal models were wrong, the rescue rates were reported as 0.615 for concat, 0.769 for CA, 0.538 for GCA, and 0.923 for RA-GCA.

**Interpretation:** RA-GCA rescued the largest fraction of the small set where both unimodal models failed, but it also caused many more regressions and preserved fewer video-unique correct predictions. A high rescue rate alone does not make it the strongest fusion model. CA had the best overall balance in this pilot.

These are paired predictive-performance comparisons, not causal attribution of which modality caused a prediction to be correct.

---

# Part VI — Robustness experiments

## 10. Corruption scenarios

### 10.1 Evaluation design [ARTIFACT-VERIFIED: `protocol_audit.json`]

The pilot evaluated:
- Clean.
- Audio noise at severities 20%, 40%, and 60%.
- Audio time masking at 30%.
- Video blur at 30%.
- Video frame dropping at 15%, 30%, and 45%.
- Both modalities degraded at 30%.

Training modality augmentation probability was 0.35 per modality, and the protocol says the same training augmentations were applied to all six arms.

## 11. Macro-F1 under corruption [ARTIFACT-VERIFIED: `robustness_metrics.csv`]

| Condition | Concat | CA | GCA | RA-GCA |
|---|---:|---:|---:|---:|
| Clean | 0.8629 | **0.9777** | 0.9157 | 0.8672 |
| Audio noise 20 | 0.8755 | **0.9756** | 0.9197 | 0.8688 |
| Audio noise 40 | 0.8815 | **0.9776** | 0.9247 | 0.8746 |
| Audio noise 60 | 0.8908 | **0.9755** | 0.9361 | 0.8802 |
| Audio time mask 30 | 0.8922 | **0.9761** | 0.9411 | 0.8723 |
| Video blur 30 | 0.8490 | **0.9616** | 0.9017 | 0.8787 |
| Video frame drop 15 | 0.8460 | **0.9711** | 0.8866 | 0.8658 |
| Video frame drop 30 | 0.8183 | **0.9388** | 0.8727 | 0.8313 |
| Video frame drop 45 | 0.7658 | **0.8958** | 0.8511 | 0.7679 |
| Both degraded 30 | 0.8280 | **0.9409** | 0.8746 | 0.8292 |

The unimodal rows are also present in the raw robustness CSV. As expected, audio corruption does not affect video-only and video corruption does not affect audio-only; the exact table above focuses on the four fusion arms.

### 11.1 Main robustness finding [INTERPRETATION]

RA-GCA does **not** demonstrate the intended robustness advantage in this pilot:
- It trails vanilla GCA under every listed corruption condition.
- It trails CA under every listed corruption condition.
- Under 45% video frame dropping, RA-GCA Macro-F1 is 0.7679, compared with 0.8511 for GCA and 0.8958 for CA.
- CA is the strongest fusion model in every listed condition.

The pilot therefore does not support a claim that explicit reliability supervision improved robustness.

### 11.2 Unexpected metric increases [OPEN / INTERPRETATION]

Some corruption conditions produce higher Macro-F1 than clean evaluation:
- Concat improves from 0.8629 clean to 0.8908 under 60% audio noise and 0.8922 under 30% audio time masking.
- GCA improves from 0.9157 clean to 0.9361 under 60% audio noise and 0.9411 under audio time masking.
- RA-GCA also rises slightly under some audio noise settings.

This could reflect regularization-like effects, evaluation stochasticity, an augmentation/evaluation implementation issue, or another data-path detail. It should **not** be interpreted as evidence that adding noise improves the model until the corruption code, severity semantics, repeatability, and clean/corrupted sample pairing are checked.

---

# Part VII — RA-GCA diagnostics

## 12. Gate and reliability statistics

### 12.1 Clean gate values [ARTIFACT-VERIFIED: `gate_reliability_diagnostics.csv`]

| Diagnostic | GCA | RA-GCA |
|---|---:|---:|
| Audio gate mean | 0.7552 | 0.7251 |
| Audio gate std | 0.2864 | 0.2699 |
| Video gate mean | 0.6825 | 0.7301 |
| Video gate std | 0.3030 | 0.3003 |
| Audio reliability mean | — | 0.9022 |
| Audio reliability std | — | 0.0456 |
| Video reliability mean | — | 0.9436 |
| Video reliability std | — | 0.0234 |
| Audio attention confidence mean | — | 0.0693 |
| Video attention confidence mean | — | 0.0554 |
| Audio attention peak concentration mean | — | 0.0293 |
| Video attention peak concentration mean | — | 0.0257 |

These are clean-condition aggregate diagnostics only. They do not reveal how gates and reliability estimates change under every corruption condition.

## 13. Reliability tracking problem

### 13.1 Correlation with quality target [ARTIFACT-VERIFIED: `ragca_reliability_tracking.csv`]

| Modality | Spearman correlation |
|---|---:|
| Audio | **-0.941182** |
| Video | **+0.986111** |

The video reliability estimate strongly tracks the quality target in the expected positive direction. The audio value is strongly negative, which is a major diagnostic warning.

### 13.2 Reliability means across selected conditions [ARTIFACT-VERIFIED: `robustness_metrics.csv` / diagnostics]

Reported RA-GCA reliability means:
- Clean: audio 0.9022, video 0.9436.
- Audio noise 60: audio 0.9065, video 0.9436.
- Audio time mask 30: audio 0.9077, video 0.9436.
- Video frame drop 30: audio 0.9022, video 0.9224.
- Video frame drop 45: audio 0.9022, video 0.8981.

Video reliability appears to decrease as video frame dropping becomes more severe. Audio reliability barely changes or slightly increases under audio corruption, which is inconsistent with the intended behavior if larger reliability means better quality.

### 13.3 What must be debugged before changing the architecture [OPEN]

Do not immediately conclude that the audio reliability estimator is intrinsically defective. First trace the data and diagnostic semantics:

1. Is the audio quality target defined as **quality** (higher = cleaner) or **corruption severity** (higher = worse)?
2. Is the sign or transformation inverted in the audio target path?
3. Are the audio and video reliability predictions being compared with the correct modality targets?
4. Are tensor dimensions, modality indices, or output slices swapped?
5. Is the Spearman calculation using the intended prediction column and target column?
6. Are reliability targets aligned to the same samples and augmentation instances as the predictions?
7. Does the audio reliability head receive the expected corrupted audio representation during training?
8. Is the audio target distribution sufficiently varied, or is the estimator saturating?
9. Is the inference diagnostic evaluating the same corruption definitions as the training reliability supervision?

The correct next action is to inspect the exact target construction, model forward pass, loss assembly, and tracking export. Avoid changing loss weights or architecture until this trace is complete.

---

# Part VIII — Parameter counts, smoke tests, and supporting artifacts

## 14. Model sizes [ARTIFACT-VERIFIED: `architecture_parameter_counts.csv`]

| Arm | Trainable parameters |
|---|---:|
| Audio-only | 224,007 |
| Video-only | 218,856 |
| Concat | 441,961 |
| CA | 706,921 |
| GCA | 739,947 |
| RA-GCA | 757,101 |

RA-GCA is the largest of the six arms, though the difference from GCA is modest in absolute parameter count.

## 15. Architecture smoke test [ARTIFACT-VERIFIED]

The smoke-test CSV reports:
- All six arms produce logits of shape `(1, 6)`.
- Gradient flags are reported as true for both encoders.

This is a shape/gradient sanity check, not evidence of convergence or correct scientific behavior. In particular, the smoke test alone does not establish that unused encoder paths in unimodal arms are meaningful.

## 16. Other files in the uploaded archive

The multimodal result folder includes:
- `ablation_summary_by_seed.csv`
- `actual_inner_group_splits.csv`
- `architecture_parameter_counts.csv`
- `architecture_smoke_test.csv`
- six per-arm classification reports
- six confusion matrices in CSV and PNG
- `feature_cache_manifest.csv`
- `fold_metrics_by_arm.csv`
- `fusion_gain_vs_unimodal.csv`
- `gate_reliability_diagnostics.csv`
- `heldout_predictions.csv`
- `inner_group_split_audit.csv`
- `inner_training_history.csv`
- `media_pair_audit.csv`
- `preprocessing_config.json`
- `protocol_audit.json`
- `ragca_reliability_tracking.csv`
- `robustness_metrics.csv`
- `sample_level_fusion_complementarity.csv`

The archive root also contains the separate earlier audio-only model, test metrics, reports, predictions, history, split/manifest, feature cache, and excluded/read-failure logs.

---

# Part IX — Cohort reconciliation and limitations

## 17. Cohort-size discrepancy: 1,490 vs 1,410

This is one of the most important unresolved bookkeeping issues.

| Evidence source | Recordings | Classes | Groups | Status |
|---|---:|---:|---:|---|
| Earlier full raw audit | 1,705 nonzero FLAC | — | — | Conversation-recorded |
| Labelled raw audit | 1,615 | 7 | — | Conversation-recorded |
| Primary manifest | 1,490 | 7 | 119 | Conversation-recorded and ZIP-verified |
| ZIP `dataset_manifest.csv` | 1,490 | 7 | group IDs present | Artifact-verified |
| Six-arm pilot protocol | 1,410 | 6 | 111 | Artifact-verified |
| Six-arm held-out test | 283 | 6 | outer fold | Artifact-verified |

The pilot is missing 80 recordings relative to the 1,490-row manifest and excludes class `06`. The available protocol audit does not explain whether this is due to:
- AVI eligibility filtering,
- class exclusion,
- failed feature extraction,
- group/fold constraints,
- a deliberate class-selection decision,
- or a notebook/configuration mismatch.

**Do not describe the six-arm pilot as a full seven-class experiment.** The current artifact says six classes.

## 18. Other limitations

1. **One seed and one outer fold only.** The pilot has seed 42 and fold 1. There are no meaningful across-seed or across-fold standard deviations yet.
2. **Class `06` absent from the pilot.** The pilot cannot support conclusions about all seven manifest classes.
3. **Cohort selection is unresolved.** The 1,410-recording cohort must be reconciled with the 1,490-recording manifest.
4. **Precise audio-video synchronization is not established.** The protocol uses clip-relative tokens.
5. **RA-GCA has a reliability diagnostic anomaly.** Audio reliability has a strongly negative Spearman correlation with the quality target.
6. **RA-GCA is weaker than GCA and CA in the current pilot.** Its intended advantage has not been demonstrated.
7. **Corruption results contain unexpected improvements.** The evaluation corruption path and severity semantics need inspection.
8. **No gate-off arm in this result archive.** The contribution of the learned gate over an otherwise identical ungated residual path has not been isolated.
9. **No independent replication yet.** The metrics are from one held-out fold of one seed.
10. **No causal modality attribution.** Rescue/regression counts are paired prediction analyses, not causal explanations.

---

# Part X — Current evidence-based conclusions

## 19. What can be said now

Based on the artifacts currently inspected:

1. The THERNESS dataset has a usable audio/video subset, and a 1,490-recording seven-class manifest/split was produced.
2. An earlier audio-only seven-class CNN achieved 78.19% test accuracy and 81.93% Macro-F1 on its own split.
3. A later six-arm multimodal pilot used 1,410 recordings, 111 configuration groups, six classes, seed 42, and one outer group-disjoint fold.
4. In that pilot, every fusion method exceeded the best unimodal Macro-F1.
5. Ordinary cross-attention was the strongest method in the pilot: 97.53% accuracy and 97.77% Macro-F1.
6. Vanilla GCA exceeded concatenation in clean Macro-F1, but was below CA.
7. RA-GCA did not improve over vanilla GCA or CA, either on clean performance or the listed corruption scenarios.
8. The audio reliability estimator appears to have a target/prediction alignment or direction problem that must be investigated.
9. The present results are promising evidence that audio and video contain complementary information, but they are not yet sufficient for a paper-level generalization claim.

## 20. What cannot be claimed yet

Do not claim:
- That gated cross-attention is better than plain cross-attention.
- That RA-GCA improves robustness.
- That reliability supervision works for both modalities.
- That the result generalizes across configurations, folds, or random seeds.
- That all seven THERNESS classes were evaluated in the multimodal pilot.
- That the model learned precise audio-video synchronization.
- That adding noise improves performance.
- That the observed CA result is definitive or statistically significant.

---

# Part XI — Next research actions, in priority order

## 21. Priority 1: audit RA-GCA reliability target flow

Inspect and document:
- The exact audio/video quality-target formulas.
- Whether quality is `1 - severity` or severity itself.
- Per-modality target tensors before loss.
- Predicted reliability tensors before/after activation.
- Modality-to-head mapping.
- Batch/sample alignment.
- Reliability loss values per modality.
- Correlation code and exported CSV construction.

Run a small controlled unit test with known examples:
- Clean audio + clean video.
- Corrupted audio + clean video.
- Clean audio + corrupted video.
- Both corrupted.

For each case, verify that predicted reliability moves in the intended direction and that the gate reacts consistently.

## 22. Priority 2: validate corruption implementation

For every corruption:
- Inspect the actual transformation.
- Verify the requested severity numerically.
- Verify it is applied to the intended modality only.
- Verify the clean and corrupted versions are paired sample-for-sample.
- Repeat evaluation with deterministic corruption seeds.
- Check whether evaluation accidentally uses stochastic transformations or train-time augmentation.
- Explain why some corruptions increase Macro-F1 before drawing conclusions.

## 23. Priority 3: reconcile the pilot cohort

Create a row-level inclusion/exclusion report from the 1,490-row manifest to the 1,410-row multimodal feature cache:
- Which 80 rows were excluded?
- How many excluded rows belong to class `06`?
- How many lack a valid AVI?
- Were any excluded for decode failure, feature extraction, or group/fold reasons?
- Was the six-class selection deliberate?

The exact exclusion list should be saved as a CSV and tied to the feature-cache manifest.

## 24. Priority 4: complete controlled comparisons

After the implementation and cohort are stable:
- Run the same group-aware outer folds for all arms.
- Use multiple seeds.
- Keep encoders, data, folds, augmentation policy, and training protocol matched.
- Include a gate-off ablation.
- Preserve all held-out predictions.
- Report mean ± standard deviation and paired fold/seed comparisons.
- Report per-class metrics and confusion matrices.
- Report clean and corruption performance.
- Report reliability calibration/tracking by modality and corruption severity.

The earlier plan discussed five seeds: `[42, 123, 2024, 7, 99]`, and configuration-group-aware 70/15/15 splitting was also discussed. These were planning choices, not proof that the uploaded pilot ran them. The actual uploaded pilot only completed seed 42, outer fold 1.

## 25. Priority 5: keep the scientific conclusion open

If corrected RA-GCA still trails GCA, that is a valid research result. Possible explanations to investigate include:
- The reliability target may be too easy or too noisy.
- Reliability estimates may not align with the usefulness of a modality for a particular class/sample.
- Global modality quality may not capture local token-level usefulness.
- Attention entropy/peak concentration may not be reliable indicators of cross-modal message quality.
- The reliability loss may compete with classification learning.
- A reliability-conditioned gate may over-suppress useful complementary information.

These are hypotheses for testing, not established explanations.

---

# Part XII — Evidence inventory and files still needed

## 26. Files already available in the inspected ZIP

The current uploaded `results (2)(1).zip` is sufficient to document:
- The older audio-only seven-class result metrics and split.
- The six-arm pilot metrics.
- The pilot protocol and preprocessing configuration.
- Pilot robustness metrics.
- RA-GCA gate/reliability diagnostics.
- Per-class reports and confusion matrices.
- Held-out predictions and complementarity counts.
- Parameter counts and smoke test.
- The 1,490-row manifest and 1,490-row split manifest.
- The 1,410-row media-pair audit.

## 27. Please upload these additional archives/artifacts

To make this a genuinely complete research history rather than a memory-based reconstruction, the most useful missing files are:

### A. The actual notebooks used for each experiment
1. The notebook that produced the earlier audio-only seven-class result.
2. The exact notebook/script that produced `therness_multimodal_reliability_aware_gca`.
3. Any earlier notebook versions that implemented the initial concat/CA/GCA comparisons.
4. The corrected/fixed notebook version, if it differs from the one used to produce the ZIP.

The source code is essential for understanding the 1,490 → 1,410 cohort transition, the excluded class `06`, the reliability-target sign issue, and corruption transformations.

### B. Earlier dataset audit outputs
1. The first local audit report (1,856 FLAC / 61 zero-byte / 87 AVI-CSV pairs).
2. The complete HF-copy audit report (29,853 files / 15.74 GB / 1,705 FLAC / 1,704 AVI).
3. The Kaggle audit output folder or its ZIP (`therness_audit_output`).
4. The primary manifest-generation/preprocessing audit report.
5. Any exclusion/failed-decode CSVs from the 1,490-to-1,410 filtering stage.

### C. Any later or parallel training runs
1. Results ZIPs from additional seeds or folds.
2. Any full multi-fold run output.
3. Any gate-off ablation output.
4. Any corrected RA-GCA run after reliability debugging.
5. Any results archive that contains more than the one pilot fold.

### D. Logs and configuration
1. Full training logs/stdout/stderr.
2. Exact hyperparameter/config YAML or JSON.
3. Git commit hash or notebook version used for the pilot.
4. Feature extraction logs and feature-cache manifest.
5. Per-epoch training histories for each arm.
6. Corruption-generation code/config and deterministic seeds.

### E. External comparison/reference material
1. The Intel robotic-welding paper or notes used to motivate the study.
2. Any comparison notes or extracted results from the Intel dataset/paper.
3. Any literature review or research proposal draft that framed the novelty claim.

**Upload priority:** the exact multimodal notebook/source code first, then any later results ZIPs, then the Kaggle audit ZIP/logs. Those three categories will resolve the biggest unknowns.

---

# Appendix A — Chronological timeline

| Date / period | Event | Evidence status |
|---|---|---|
| 1 Nov 2026 | Research question framed around concat vs plain attention vs gated cross-attention on THERNESS audio/video | Conversation-recorded |
| 1 Nov 2026 | Dataset-card counts and seven label codes reviewed | Conversation-recorded |
| 1 Nov 2026 | One CSV timing excerpt inspected; 142 rows over ~15.83 s, while associated FLAC was reported as 38 s | Conversation-recorded |
| Early Nov 2026 | Initial local copy audit found 1,856 FLAC, 61 zero-byte, 87 AVI/CSV pairs | Conversation-recorded |
| Early Nov 2026 | Complete HF copy reported: 29,853 files, 15.74 GB, 1,705 FLAC, 1,704 AVI, 1 unmatched audio | Conversation-recorded |
| Nov 2026 | Kaggle integrity audit reported full FLAC decoding and 1,704 valid AVI files; 1,615 labelled + 90 unlabelled | Conversation-recorded |
| Nov 2026 | Primary manifest audit reported 1,490 recordings, 119 groups, 1,489 A/V pairs | Conversation-recorded |
| Nov 2026 | Earlier audio-only seven-class CNN experiment completed; test Macro-F1 81.93% | Conversation-recorded + ZIP artifact |
| Nov 2026 | Six-arm RA-GCA pilot implemented and run for seed 42, outer fold 1 | ZIP artifact |
| 4 Dec 2026 | Pilot results consolidated; CA leads, RA-GCA underperforms, audio reliability tracking anomaly identified | ZIP artifact + interpretation |

---

# Appendix B — Core research question and current status

**Primary question:** Does gated cross-attention improve multimodal welding-defect classification over concatenation and ordinary cross-attention?

**Extension:** Can explicit, learned modality-reliability supervision make the gate more robust to controlled audio/video degradation?

**Current empirical answer:** In the one-fold, seed-42, six-class pilot, fusion improves over unimodal baselines, ordinary cross-attention is strongest, vanilla GCA is second among the attention-based methods, and RA-GCA has not demonstrated an advantage. Its audio reliability tracking is suspiciously inverted and should be debugged before drawing conclusions about the architecture itself.

**Current status:** preliminary pilot; not final validation.

