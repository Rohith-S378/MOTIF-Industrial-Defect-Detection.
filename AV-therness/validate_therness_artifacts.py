"""
Validate preserved THERNESS pilot artifacts without requiring raw media.

The script checks file presence and basic schema consistency. It deliberately
does not convert the pilot into a success claim.
"""

import csv
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PILOT = ROOT / "AV-therness" / "therness_multimodal_reliability_aware_gca"

REQUIRED_FILES = [
    PILOT / "preprocessing_config.json",
    PILOT / "protocol_audit.json",
    PILOT / "fold_metrics_by_arm.csv",
    PILOT / "robustness_metrics.csv",
    PILOT / "ragca_reliability_tracking.csv",
    PILOT / "heldout_predictions.csv",
    PILOT / "gate_reliability_diagnostics.csv",
    PILOT / "architecture_parameter_counts.csv",
]

EXPECTED_ARMS = {
    "audio_only",
    "video_only",
    "concat",
    "ca",
    "gca",
    "ragca",
}


def read_csv(path):
    with path.open("r", newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def main():
    success = True

    for path in REQUIRED_FILES:
        if not path.is_file():
            print(f"FAIL: missing required artifact: {path.relative_to(ROOT)}")
            success = False

    protocol_path = PILOT / "protocol_audit.json"
    preprocessing_path = PILOT / "preprocessing_config.json"

    if protocol_path.is_file():
        protocol = json.loads(protocol_path.read_text(encoding="utf-8"))
        if protocol.get("run_mode") != "pilot":
            print("FAIL: protocol run_mode is not pilot")
            success = False
        if protocol.get("n_recordings") != 1410:
            print("FAIL: expected 1410 pilot recordings")
            success = False
        if set(protocol.get("experimental_arms", [])) != EXPECTED_ARMS:
            print("FAIL: experimental arm set does not match six expected arms")
            success = False
        if protocol.get("sensor_csv_used") is not False:
            print("FAIL: sensor CSV usage must remain false for this pilot")
            success = False

    if preprocessing_path.is_file():
        preprocessing = json.loads(preprocessing_path.read_text(encoding="utf-8"))
        if preprocessing.get("audio", {}).get("temporal_tokens") != 96:
            print("FAIL: audio temporal token count is not 96")
            success = False
        if preprocessing.get("video", {}).get("frames") != 96:
            print("FAIL: video frame count is not 96")
            success = False

    metrics_path = PILOT / "fold_metrics_by_arm.csv"
    if metrics_path.is_file():
        rows = read_csv(metrics_path)
        arms = {row["fusion"] for row in rows}
        if arms != EXPECTED_ARMS:
            print("FAIL: fold metrics do not contain exactly the six experimental arms")
            success = False
        if len(rows) != 6:
            print("FAIL: fold metrics should contain six arm rows for seed 42/fold 1")
            success = False

    robustness_path = PILOT / "robustness_metrics.csv"
    if robustness_path.is_file():
        rows = read_csv(robustness_path)
        if not rows:
            print("FAIL: robustness metrics are empty")
            success = False

    tracking_path = PILOT / "ragca_reliability_tracking.csv"
    if tracking_path.is_file():
        rows = read_csv(tracking_path)
        by_modality = {row["modality"]: float(row["spearman_rho"]) for row in rows}
        if by_modality.get("audio") is None or by_modality.get("video") is None:
            print("FAIL: reliability tracking must contain audio and video rows")
            success = False
        elif by_modality["audio"] > 0:
            print("WARN: audio reliability correlation is positive, not the current anomaly")
        elif by_modality["audio"] < -0.5:
            print(
                "WARN: audio reliability tracking is strongly negative and unverified"
            )

    heldout_path = PILOT / "heldout_predictions.csv"
    if heldout_path.is_file():
        rows = read_csv(heldout_path)
        if len(rows) != 1698:
            print(
                "FAIL: held-out predictions should contain "
                "283 recordings x 6 arms"
            )
            success = False

    if success:
        print(
            "PASS: required THERNESS pilot artifacts and recorded pilot schema are valid."
        )

    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
