"""
Lightweight repository consistency checks.

This script intentionally does not require the raw datasets. It validates the
documentation and configuration structure that can be committed to GitHub.
"""

import sys
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "README.md",
    "PROJECT_STATUS.md",
    "LICENSE",
    "CITATION.cff",
    "docs/three-stage-methodology.md",
    "docs/dataset-sources.md",
    "docs/kaggle-environment.md",
    "datasets/csdd/README.md",
    "datasets/neu-det/README.md",
    "datasets/therness/README.md",
    "configs/visual_csdd.yaml",
    "configs/visual_neu_det.yaml",
    "configs/therness_pilot.yaml",
    "AV-therness/README.md",
    "AV-therness/validate_therness_artifacts.py",
    "docs/acoustic-future-work.md",
    "docs/hardware-acquisition.md",
    "docs/reproducibility.md",
    "docs/research-navigation.md",
    "CONTRIBUTING.md",
    "DATA_POLICY.md",
]

CONFIG_FILES = [
    "configs/visual_csdd.yaml",
    "configs/visual_neu_det.yaml",
    "configs/therness_pilot.yaml",
]


def fail(message):
    print(f"FAIL: {message}")
    return False


def main():
    success = True

    for relative in REQUIRED_FILES:
        path = ROOT / relative
        if not path.is_file():
            success = fail(f"missing required file: {relative}")

    for relative in CONFIG_FILES:
        path = ROOT / relative
        if not path.is_file():
            continue
        try:
            with path.open("r", encoding="utf-8") as handle:
                config = yaml.safe_load(handle)
            if not isinstance(config, dict):
                success = fail(f"YAML root is not a mapping: {relative}")
        except yaml.YAMLError as error:
            success = fail(f"invalid YAML in {relative}: {error}")

    csdd_yaml = ROOT / "CSDD" / "CSDD_yolo_sliced" / "data.yaml"
    neu_yaml = ROOT / "NEU-DET" / "results" / "neu_yolo" / "data.yaml"

    for path in (csdd_yaml, neu_yaml):
        if not path.is_file():
            success = fail(
                f"missing preserved data.yaml: {path.relative_to(ROOT)}"
            )
            continue
        try:
            with path.open("r", encoding="utf-8") as handle:
                config = yaml.safe_load(handle)
            if config.get("nc") not in (3, 6):
                success = fail(f"unexpected nc in {path.relative_to(ROOT)}")
        except (yaml.YAMLError, AttributeError) as error:
            success = fail(
                f"invalid data.yaml {path.relative_to(ROOT)}: {error}"
            )

    if success:
        print("PASS: required repository files and YAML configurations are valid.")

    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
