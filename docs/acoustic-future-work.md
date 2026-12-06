# Stage 3: Real visual-acoustic casting system

## Status

**Proposed and blocked by unavailable synchronized acoustic data.**

No acoustic-only casting model, paired casting dataset, synchronized sensor
system, or physical prototype is present in this repository.

## Why Stage 3 is separate

The CSDD and NEU-DET work establishes visual baselines.

The THERNESS work establishes a preliminary multimodal research framework.

Neither activity proves that real casting acoustic data can be collected,
synchronized, or fused into a reliable industrial inspection system.

Stage 3 must therefore begin from explicit data collection and validation,
not by assuming that THERNESS results transfer to casting specimens.

## Required acquisition system

The proposal describes a future synchronized system using:

- Camera for visual surface capture.
- Piezoelectric or contact acoustic sensor.
- Amplifier and analogue signal conditioning.
- Trigger or microcontroller for synchronized capture.
- Fixed specimen positioning.
- Controlled illumination.
- Shared timestamp or trigger event.
- Label and defect-ground-truth record.

No claim is made that this hardware has been purchased, assembled, or tested.

## Defect-ground-truth protocol

Before model training, define:

- Defect class names.
- Defect localization format.
- Surface-versus-internal defect status.
- Inspection or NDT reference method.
- Labeller or subject-matter expert responsible for ground truth.
- Repeatability and inter-reviewer agreement.
- Train/validation/test specimen split.
- Rules for specimens appearing in only one split.

Do not split repeated images from the same specimen across folds.

## Acoustic data requirements

- Raw waveform or event-recorded format.
- Sampling rate.
- Channel count.
- Trigger and stop conditions.
- Pre-event and post-event duration.
- Sensor position.
- Specimen position.
- Tap or excitation mechanism.
- Environmental noise measurements.
- Calibration/reference recordings.

## Synchronization requirements

The data collection system must record the relationship between:

- Camera capture time.
- Acoustic event time.
- Mechanical trigger time.
- Specimen identity.
- Ground-truth label.

A shared trigger is more defensible than post hoc timestamp alignment only.
The actual synchronization error must be measured and reported.

## Proposed model stages

1. Acoustic-only baseline.
2. Vision-only baseline using the selected Stage 1 model.
3. Plain concatenation.
4. Cross-attention.
5. Gated cross-attention.
6. Reliability-aware gated cross-attention only after reliability supervision
   is independently validated.
7. Optimal Transport components only as controlled ablations.

## Edge deployment requirements

- Quantized model format.
- CPU/GPU/NPU-specific benchmark.
- End-to-end latency.
- Per-sample preprocessing latency.
- Memory use.
- Throughput.
- Startup time.
- Thermal behavior.
- Failure and fallback behavior.
- Monitoring and model-version record.

## Completion criteria

Stage 3 is complete only after:

- A real casting dataset exists.
- Specimen-level labels are verified.
- Visual, acoustic, and paired baselines are tested.
- Fusion improves over the independent baselines with repeatable folds.
- Synchronization error is measured.
- Hardware acquisition is verified.
- Edge inference is deployed.
- Field or reference-facility validation is documented.
