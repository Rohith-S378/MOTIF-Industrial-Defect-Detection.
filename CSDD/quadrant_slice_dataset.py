"""
quadrant_slice_dataset.py

Pre-slices a full-resolution YOLO dataset (images + labels) into 2x2 overlapping
quadrants, remapping/clipping bounding boxes into each quadrant's own coordinate
space. This produces the ACTUAL training set you should point `yolo train` at --
never train directly on the full 3648x3648 images.

Why this exists: training must see the same spatial distribution the model will
see at inference. If you slice only at inference time (e.g. with SAHI) but train
on full images, you introduce a train/test domain mismatch and your measured
accuracy won't reflect what the deployed pipeline will actually do.

Usage:
    python quadrant_slice_dataset.py \
        --images_root /path/to/CSDD_yolo_labels/images \
        --labels_root /path/to/CSDD_yolo_labels/labels \
        --out_root    /path/to/CSDD_yolo_sliced \
        --splits train val test \
        --overlap_frac 0.08 \
        --min_box_keep_frac 0.3 \
        --keep_empty_prob 0.2

The negative-patch sampling probability applies to the training split only.
Validation and test splits keep all empty quadrants so benchmark splits are
not randomly subsampled.

Output layout (matches Ultralytics expectations, ready to point data.yaml at):
    CSDD_yolo_sliced/
      images/{split}/*.jpg   (each original image -> 4 quadrant crops)
      labels/{split}/*.txt
      data.yaml

Each output filename is <original_stem>_<quadrant>.jpg, e.g. 0001_tl.jpg,
0001_tr.jpg, 0001_bl.jpg, 0001_br.jpg — so you can always trace a quadrant
back to its source image if you need to debug something.
"""

import argparse
import random
from pathlib import Path

import cv2
import numpy as np

QUADRANT_NAMES = ["tl", "tr", "bl", "br"]  # top-left, top-right, bottom-left, bottom-right


def get_quadrant_bounds(img_w: int, img_h: int, overlap_frac: float):
    """
    Returns pixel bounds (x1, y1, x2, y2) for each of the 4 quadrants,
    with each quadrant extended by overlap_frac of its own size on the
    inward-facing edges, so defects near the midline aren't cut cleanly
    in half in both halves.
    """
    mid_x, mid_y = img_w // 2, img_h // 2
    ov_x = int(mid_x * overlap_frac)
    ov_y = int(mid_y * overlap_frac)

    bounds = {
        "tl": (0,               0,               mid_x + ov_x,   mid_y + ov_y),
        "tr": (mid_x - ov_x,    0,               img_w,          mid_y + ov_y),
        "bl": (0,               mid_y - ov_y,    mid_x + ov_x,   img_h),
        "br": (mid_x - ov_x,    mid_y - ov_y,    img_w,          img_h),
    }
    return bounds


def yolo_line_to_abs_box(line: str, img_w: int, img_h: int):
    parts = line.split()
    cls_id = int(parts[0])
    cx, cy, w, h = map(float, parts[1:5])
    x1 = (cx - w / 2) * img_w
    y1 = (cy - h / 2) * img_h
    x2 = (cx + w / 2) * img_w
    y2 = (cy + h / 2) * img_h
    return cls_id, x1, y1, x2, y2


def clip_box_to_quadrant(box, quad_bounds, min_keep_frac):
    """
    box: (cls_id, x1, y1, x2, y2) in original-image pixel coords
    quad_bounds: (qx1, qy1, qx2, qy2) in original-image pixel coords

    Returns (cls_id, clipped_x1, clipped_y1, clipped_x2, clipped_y2) in
    original-image coords if enough of the box survives clipping, else None.
    """
    cls_id, x1, y1, x2, y2 = box
    qx1, qy1, qx2, qy2 = quad_bounds

    orig_area = max(1.0, (x2 - x1) * (y2 - y1))

    ix1, iy1 = max(x1, qx1), max(y1, qy1)
    ix2, iy2 = min(x2, qx2), min(y2, qy2)

    if ix2 <= ix1 or iy2 <= iy1:
        return None  # no overlap at all

    inter_area = (ix2 - ix1) * (iy2 - iy1)
    if inter_area / orig_area < min_keep_frac:
        return None  # too little of the original defect survives

    return cls_id, ix1, iy1, ix2, iy2


def process_image(img_path: Path, label_path: Path, out_img_dir: Path, out_label_dir: Path,
                   overlap_frac: float, min_keep_frac: float, keep_empty_prob: float, rng: random.Random):
    img = cv2.imread(str(img_path))
    if img is None:
        print(f"  [WARN] could not read {img_path}")
        return {"quadrants_written": 0, "quadrants_skipped_empty": 0}

    h_img, w_img = img.shape[:2]

    boxes = []
    if label_path.exists():
        with open(label_path) as f:
            for line in f:
                if line.strip():
                    boxes.append(yolo_line_to_abs_box(line, w_img, h_img))

    quad_bounds = get_quadrant_bounds(w_img, h_img, overlap_frac)

    stats = {"quadrants_written": 0, "quadrants_skipped_empty": 0}

    for quad_name, (qx1, qy1, qx2, qy2) in quad_bounds.items():
        crop = img[qy1:qy2, qx1:qx2]
        qw, qh = qx2 - qx1, qy2 - qy1

        quad_boxes = []
        for box in boxes:
            clipped = clip_box_to_quadrant(box, (qx1, qy1, qx2, qy2), min_keep_frac)
            if clipped is None:
                continue
            cls_id, cx1, cy1, cx2, cy2 = clipped
            # translate into quadrant-local pixel coords, then normalize
            lx1, ly1, lx2, ly2 = cx1 - qx1, cy1 - qy1, cx2 - qx1, cy2 - qy1
            cx = (lx1 + lx2) / 2 / qw
            cy = (ly1 + ly2) / 2 / qh
            w_norm = (lx2 - lx1) / qw
            h_norm = (ly2 - ly1) / qh
            quad_boxes.append((cls_id, cx, cy, w_norm, h_norm))

        # subsample empty (no-defect) quadrants so training set isn't
        # flooded with pure-background patches
        if len(quad_boxes) == 0:
            if rng.random() > keep_empty_prob:
                stats["quadrants_skipped_empty"] += 1
                continue

        out_stem = f"{img_path.stem}_{quad_name}"
        cv2.imwrite(str(out_img_dir / f"{out_stem}.jpg"), crop)
        with open(out_label_dir / f"{out_stem}.txt", "w") as f:
            for cls_id, cx, cy, w_norm, h_norm in quad_boxes:
                f.write(f"{cls_id} {cx:.6f} {cy:.6f} {w_norm:.6f} {h_norm:.6f}\n")
        stats["quadrants_written"] += 1

    return stats


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--images_root", required=True, type=str)
    ap.add_argument("--labels_root", required=True, type=str)
    ap.add_argument("--out_root", required=True, type=str)
    ap.add_argument("--splits", nargs="+", default=["train", "val", "test"])
    ap.add_argument("--overlap_frac", type=float, default=0.08,
                     help="Fraction of quadrant size to extend inward, so boxes near the midline aren't cleanly bisected")
    ap.add_argument("--min_box_keep_frac", type=float, default=0.3,
                     help="Minimum fraction of a box's area that must fall inside a quadrant to keep it")
    ap.add_argument("--keep_empty_prob", type=float, default=0.2,
                     help="Probability of keeping a quadrant that contains zero defects, as a negative example")
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    rng = random.Random(args.seed)
    images_root = Path(args.images_root)
    labels_root = Path(args.labels_root)
    out_root = Path(args.out_root)

    for split in args.splits:
        img_dir = images_root / split
        label_dir = labels_root / split
        out_img_dir = out_root / "images" / split
        out_label_dir = out_root / "labels" / split
        out_img_dir.mkdir(parents=True, exist_ok=True)
        out_label_dir.mkdir(parents=True, exist_ok=True)

        if not img_dir.exists():
            print(f"[SKIP] {split}: {img_dir} not found")
            continue

        img_files = sorted(list(img_dir.glob("*.jpg")) + list(img_dir.glob("*.png")))
        total_written, total_skipped_empty = 0, 0
        effective_keep_empty_prob = args.keep_empty_prob if split == "train" else 1.0

        print(f"[{split}] slicing {len(img_files)} images into quadrants...")
        for img_path in img_files:
            label_path = label_dir / f"{img_path.stem}.txt"
            stats = process_image(img_path, label_path, out_img_dir, out_label_dir,
                                   args.overlap_frac, args.min_box_keep_frac,
                                   effective_keep_empty_prob, rng)
            total_written += stats["quadrants_written"]
            total_skipped_empty += stats["quadrants_skipped_empty"]

        print(f"[{split}] done: {total_written} quadrant patches written, "
              f"{total_skipped_empty} empty quadrants subsampled out")

    names = ["Scratch", "Spot", "Rust"]
    yaml_lines = [f"path: {out_root.resolve()}"]
    for split in args.splits:
        yaml_lines.append(f"{split}: images/{split}")
    yaml_lines.append(f"\nnc: {len(names)}")
    yaml_lines.append(f"names: {names}")
    (out_root / "data.yaml").write_text("\n".join(yaml_lines))
    print(f"\ndata.yaml written to {out_root / 'data.yaml'}")


if __name__ == "__main__":
    main()
