# Hardware acquisition proposal

## Status

This document records the project proposal. It does not indicate that hardware
has been purchased, assembled, or validated.

## Proposed capture components

The proposal mentions or evaluates:

- Raspberry Pi 5 host.
- Raspberry Pi Camera Module 3.
- Controlled LED illumination.
- Fixed specimen jig and camera mount.
- Piezoelectric surface sensor.
- LM358 or equivalent amplifier.
- Raspberry Pi Pico or other trigger microcontroller.
- High-endurance microSD storage.
- Casting specimen starter set.
- Edge accelerator or benchmarked external accelerator.

Specific component configurations must be verified against the final
assembled system. The proposal also evaluates alternatives, so no accelerator
should be described as final until deployment measurements exist.

## Proposed synchronization

A microcontroller or dedicated trigger should create a shared event for:

- Camera capture.
- Acoustic recording.
- Tap or excitation event.

The system should store:

- Specimen ID.
- Capture ID.
- Trigger timestamp.
- Camera frame timestamps.
- Audio start and stop timestamps.
- Operator or automation state.

## Proposed acquisition sequence

1. Mount the specimen in a repeatable jig.
2. Set the camera and illumination.
3. Position the acoustic sensor.
4. Calibrate sensor gain.
5. Record an empty/reference baseline.
6. Trigger the camera and acoustic acquisition.
7. Apply the controlled excitation.
8. Capture the visual frame sequence.
9. Record the acoustic waveform.
10. Store the pair with a specimen and capture ID.
11. Record the ground-truth defect label separately.

## Safety and measurement controls

- Mechanical actuation must be guarded.
- Electrical wiring must be reviewed.
- Sensor gain must not exceed safe hardware limits.
- The specimen jig must prevent movement.
- Raw sensor data should be screened for clipping.
- Environmental noise should be recorded.
- Repeated captures should use a documented protocol.

## Future validation

The hardware work is not complete until:

- Capture is repeatable.
- Audio/video synchronization error is quantified.
- Sensor placement is reproducible.
- Samples cover sufficient defect classes.
- Reference NDT or physical ground truth exists.
- Edge inference is tested in the same conditions as acquisition.
