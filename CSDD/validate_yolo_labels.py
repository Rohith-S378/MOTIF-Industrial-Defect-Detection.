"""
validate_yolo_labels.py

Draws generated YOLO bboxes over the original CSDD images so you can visually
sanity-check the conversion before training on it. Run this BEFORE trusting
csdd_to_yolo.py's output.

Usage:
    python validate_yolo_labels.py \
        --img_dir /path/to/CSDD/img/train \
        --label_dir /path/to/CSDD_yolo_labels/labels/train \
        --out_dir /path/to/validation_overlays \
        --num_samples 20

Also computes a defect-size histogram (post-conversion, in pixels, at ORIGINAL
3648x3648 resolution) so you can compare against the paper's table and decide
resize vs. tiling with real numbers instead of guessing.
"""

import argparse
import random
from pathlib import Path

import cv2
import numpy as np

CLASS_NAMES = ["Scratch", "Spot", "Rust"]
COLORS = [(0, 255, 0), (0, 165, 255), (0, 0, 255)]  # BGR: green, orange, red


def draw_boxes(img_path: Path, label_path: Path, out_path: Path):
    img = cv2.imread(str(img_path))
    if img is None:
        print(f"  [WARN] could not read {img_path}")
        return
    h_img, w_img = img.shape[:2]

    if not label_path.exists():
        cv2.imwrite(str(out_path), img)
        return

    with open(label_path) as f:
        lines = [l.strip() for l in f if l.strip()]

    for line in lines:
        parts = line.split()
        cls_id = int(parts[0])
        cx, cy, w, h = map(float, parts[1:5])

        x1 = int((cx - w / 2) * w_img)
        y1 = int((cy - h / 2) * h_img)
        x2 = int((cx + w / 2) * w_img)
        y2 = int((cy + h / 2) * h_img)

        color = COLORS[cls_id % len(COLORS)]
        cv2.rectangle(img, (x1, y1), (x2, y2), color, 3)
        cv2.putText(img, CLASS_NAMES[cls_id], (x1, max(0, y1 - 8)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)

    cv2.imwrite(str(out_path), img)


def collect_size_stats(label_dir: Path, img_w: int, img_h: int):
    """Pixel-space width/height per class, at original resolution."""
    sizes = {name: [] for name in CLASS_NAMES}
    for label_path in label_dir.glob("*.txt"):
        with open(label_path) as f:
            for line in f:
                parts = line.split()
                if len(parts) < 5:
                    continue
                cls_id = int(parts[0])
                w_norm, h_norm = float(parts[3]), float(parts[4])
                sizes[CLASS_NAMES[cls_id]].append((w_norm * img_w, h_norm * img_h))
    return sizes


def print_size_summary(sizes: dict):
    print("\n=== Defect size summary (pixels, original resolution) ===")
    for cls_name, wh_list in sizes.items():
        if not wh_list:
            print(f"{cls_name}: no instances")
            continue
        widths = np.array([w for w, h in wh_list])
        heights = np.array([h for w, h in wh_list])
        print(f"\n{cls_name} (n={len(wh_list)}):")
        print(f"  width  - min:{widths.min():.0f} mean:{widths.mean():.0f} "
              f"median:{np.median(widths):.0f} max:{widths.max():.0f}")
        print(f"  height - min:{heights.min():.0f} mean:{heights.mean():.0f} "
              f"median:{np.median(heights):.0f} max:{heights.max():.0f}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--img_dir", required=True, type=str)
    ap.add_argument("--label_dir", required=True, type=str)
    ap.add_argument("--out_dir", required=True, type=str)
    ap.add_argument("--num_samples", type=int, default=20)
    ap.add_argument("--img_w", type=int, default=None,
                    help="Original image width; inferred from the first source image if omitted")
    ap.add_argument("--img_h", type=int, default=None,
                    help="Original image height; inferred from the first source image if omitted")
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    img_dir = Path(args.img_dir)
    label_dir = Path(args.label_dir)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    img_files = sorted(list(img_dir.glob("*.jpg")) + list(img_dir.glob("*.png")))
    if not img_files:
        raise FileNotFoundError(f"No JPG or PNG images found in {img_dir}")

    rng = random.Random(args.seed)
    sample = rng.sample(img_files, min(args.num_samples, len(img_files)))

    if args.img_w is None or args.img_h is None:
        inferred = cv2.imread(str(img_files[0]))
        if inferred is None:
            raise RuntimeError(f"Could not read source image: {img_files[0]}")
        inferred_h, inferred_w = inferred.shape[:2]
        img_w = args.img_w if args.img_w is not None else inferred_w
        img_h = args.img_h if args.img_h is not None else inferred_h
    else:
        img_w = args.img_w
        img_h = args.img_h

    print(f"Drawing {len(sample)} sample overlays to {out_dir} ...")
    for img_path in sample:
        label_path = label_dir / f"{img_path.stem}.txt"
        out_path = out_dir / f"{img_path.stem}_overlay.jpg"
        draw_boxes(img_path, label_path, out_path)

    sizes = collect_size_stats(label_dir, img_w, img_h)
    print_size_summary(sizes)

    print(f"\nOpen a few files in {out_dir} and eyeball them against the raw masks "
          "before you trust this label set. Look specifically for:\n"
          "  - boxes that look like several defects merged into one (esp. Rust)\n"
          "  - boxes touching image edges (check if that's real or a crop artifact)\n"
          "  - tiny boxes that are probably noise the min_area filter should have caught")


if __name__ == "__main__":
    main()
