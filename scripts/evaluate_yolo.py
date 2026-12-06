"""
Evaluate a preserved Ultralytics YOLO checkpoint on a dataset split.

This script is intended for CSDD and NEU-DET. It reads class names from
data.yaml, runs Ultralytics validation, and writes machine-readable summaries.
"""

import argparse
import csv
import json
from pathlib import Path

import yaml
from ultralytics import YOLO


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True)
    parser.add_argument("--data", required=True)
    parser.add_argument("--split", default="test", choices=["train", "val", "test"])
    parser.add_argument("--imgsz", type=int, required=True)
    parser.add_argument("--device", default="0")
    parser.add_argument("--project", default="experiments/evaluation")
    parser.add_argument("--name", default="yolo-evaluation")
    parser.add_argument("--batch", type=int, default=16)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()

    data_path = Path(args.data)
    with data_path.open("r", encoding="utf-8") as handle:
        data_config = yaml.safe_load(handle)

    names = data_config["names"]
    model = YOLO(args.model)
    results = model.val(
        data=str(data_path),
        split=args.split,
        imgsz=args.imgsz,
        device=args.device,
        batch=args.batch,
        workers=args.workers,
        project=args.project,
        name=args.name,
        plots=True,
        save_json=True,
        save_txt=True,
    )

    box = results.box
    overall = {
        "model": str(Path(args.model).resolve()),
        "data": str(data_path.resolve()),
        "split": args.split,
        "imgsz": args.imgsz,
        "precision": float(box.p.mean()),
        "recall": float(box.r.mean()),
        "map50": float(box.map50),
        "map50_95": float(box.map),
    }

    per_class = []
    for index, class_name in enumerate(names):
        per_class.append({
            "class_id": index,
            "class_name": class_name,
            "precision": float(box.p[index]) if len(box.p) > index else None,
            "recall": float(box.r[index]) if len(box.r) > index else None,
            "ap50": float(box.ap50[index]) if len(box.ap50) > index else None,
            "ap50_95": float(box.ap[index]) if len(box.ap) > index else None,
        })

    output_dir = Path(args.project) / args.name
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "overall_metrics.json").write_text(
        json.dumps(overall, indent=2),
        encoding="utf-8",
    )
    (output_dir / "per_class_metrics.json").write_text(
        json.dumps(per_class, indent=2),
        encoding="utf-8",
    )

    fields = ["class_id", "class_name", "precision", "recall", "ap50", "ap50_95"]
    with (output_dir / "per_class_metrics.csv").open(
        "w", newline="", encoding="utf-8"
    ) as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(per_class)

    print(json.dumps(overall, indent=2))
    print(f"Saved evaluation reports to: {output_dir}")


if __name__ == "__main__":
    main()
