.PHONY: validate validate-csd compile

validate:
	python scripts/validate_repository.py
	python AV-therness/validate_therness_artifacts.py

validate-csd:
	python CSDD/validate_yolo_labels.py --help
	python CSDD/quadrant_slice_dataset.py --help
	python CSDD/csdd_to_yolo.py --help

compile:
	python -m compileall CSDD NEU-DET AV-therness scripts
