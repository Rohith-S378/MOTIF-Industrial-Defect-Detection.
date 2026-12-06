"""
csdd_to_yolo.py

Converts CSDD pixel-level semantic masks (values 0=bg, 1=Scratch, 2=Spot, 3=Rust)
into YOLO-format bounding box labels via connected-component analysis.

Usage:
    python csdd_to_yolo.py \
        --csdd_root /path/to/CSDD \
        --out_root  /path/to/CSDD_yolo_labels \
        --min_area  20 \
        --splits    train val test

Expected CSDD layout (as you already confirmed):
    CSDD/
      img/{train,val,test}/*.jpg
      ground_truth/{train,val,test}/*.png   (same basename as image)

Output:
    <out_root>/{split}/*.txt   (YOLO format: class cx cy w h, all normalized 0-1)
    <out_root>/{split}_stats.json   (per-split conversion stats)
    <out_root>/data.yaml            (ready for Ultralytics training)

Known limitation: masks are semantic, not instance-labeled, so touching/overlapping
same-class defects will be merged into a single bbox by connected-component labeling.
This script reports a `possible_merges` heuristic (very large / high-aspect-ratio
components) so you can spot-check whether this is happening a lot.
"""

import argparse
import json
import os
from pathlib import Path

import numpy as np
from PIL import Image
from skimage.measure import label, regionprops

# CSDD mask value -> (YOLO class id, class name)
CLASS_MAP = {
    1: (0, "Scratch"),
    2: (1, "Spot"),
    3: (2, "Rust"),
}


def mask_to_yolo_boxes(mask: np.ndarray, min_area: int = 20, connectivity: int = 2):
    """
    Given a 2D mask with values in {0,1,2,3}, return a list of
    (yolo_class_id, x_center, y_center, w, h) in NORMALIZED [0,1] coords,
    plus per-class raw component counts (before area filtering) for stats.
    """
    h_img, w_img = mask.shape
    boxes = []
    raw_component_count = {name: 0 for _, name in CLASS_MAP.values()}
    dropped_small = {name: 0 for _, name in CLASS_MAP.values()}
    possible_merges = {name: 0 for _, name in CLASS_MAP.values()}

    for mask_val, (yolo_cls, cls_name) in CLASS_MAP.items():
        binary = (mask == mask_val)
        if not binary.any():
            continue

        labeled = label(binary, connectivity=connectivity)
        props = regionprops(labeled)
        raw_component_count[cls_name] += len(props)

        for p in props:
            if p.area < min_area:
                dropped_small[cls_name] += 1
                continue

            min_row, min_col, max_row, max_col = p.bbox  # max is exclusive
            box_w = max_col - min_col
            box_h = max_row - min_row

            # heuristic flag: very elongated or very large components are
            # more likely to be several merged instances rather than one defect
            aspect = max(box_w, box_h) / max(1, min(box_w, box_h))
            area_frac = p.area / (w_img * h_img)
            if aspect > 8 or area_frac > 0.05:
                possible_merges[cls_name] += 1

            cx = (min_col + max_col) / 2.0 / w_img
            cy = (min_row + max_row) / 2.0 / h_img
            w_norm = box_w / w_img
            h_norm = box_h / h_img

            boxes.append((yolo_cls, cx, cy, w_norm, h_norm))

    stats = {
        "raw_components": raw_component_count,
        "dropped_small": dropped_small,
        "possible_merges": possible_merges,
    }
    return boxes, stats


def convert_split(img_dir: Path, mask_dir: Path, label_out_dir: Path, min_area: int):
    label_out_dir.mkdir(parents=True, exist_ok=True)

    img_files = sorted([f for f in img_dir.glob("*.jpg")] + [f for f in img_dir.glob("*.png")])
    split_stats = {
        "num_images": 0,
        "num_images_zero_boxes": 0,
        "total_boxes_per_class": {name: 0 for _, name in CLASS_MAP.values()},
        "dropped_small_total": {name: 0 for _, name in CLASS_MAP.values()},
        "possible_merges_total": {name: 0 for _, name in CLASS_MAP.values()},
    }

    for img_path in img_files:
        mask_path = mask_dir / f"{img_path.stem}.png"
        if not mask_path.exists():
            print(f"  [WARN] no mask found for {img_path.name}, skipping")
            continue

        with Image.open(img_path) as image:
            img_shape = np.asarray(image).shape[:2]
        with Image.open(mask_path) as mask_image:
            mask = np.array(mask_image)
        if mask.shape[:2] != img_shape:
            raise ValueError(
                f"Image/mask shape mismatch for {img_path.name}: "
                f"{img_shape} != {mask.shape[:2]}"
            )
        if mask.ndim == 3:
            mask = mask[..., 0]  # in case it was saved as RGB

        boxes, stats = mask_to_yolo_boxes(mask, min_area=min_area)

        label_path = label_out_dir / f"{img_path.stem}.txt"
        with open(label_path, "w") as f:
            for cls_id, cx, cy, w, h in boxes:
                f.write(f"{cls_id} {cx:.6f} {cy:.6f} {w:.6f} {h:.6f}\n")

        split_stats["num_images"] += 1
        if len(boxes) == 0:
            split_stats["num_images_zero_boxes"] += 1

        for cls_id, *_ in boxes:
            cls_name = [name for v, (c, name) in CLASS_MAP.items() if c == cls_id][0]
            split_stats["total_boxes_per_class"][cls_name] += 1

        for name, v in stats["dropped_small"].items():
            split_stats["dropped_small_total"][name] += v
        for name, v in stats["possible_merges"].items():
            split_stats["possible_merges_total"][name] += v

    return split_stats


def write_data_yaml(out_root: Path, splits: list):
    names = [name for _, name in sorted(CLASS_MAP.values())]
    yaml_content = "path: " + str(out_root.resolve()) + "\n"
    if "train" in splits:
        yaml_content += "train: images/train\n"
    if "val" in splits:
        yaml_content += "val: images/val\n"
    if "test" in splits:
        yaml_content += "test: images/test\n"
    yaml_content += f"\nnc: {len(names)}\nnames: {names}\n"
    (out_root / "data.yaml").write_text(yaml_content)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csdd_root", required=True, type=str)
    ap.add_argument("--out_root", required=True, type=str)
    ap.add_argument("--min_area", type=int, default=20,
                     help="Minimum connected-component pixel area to keep as a box")
    ap.add_argument("--splits", nargs="+", default=["train", "val", "test"])
    args = ap.parse_args()

    csdd_root = Path(args.csdd_root)
    out_root = Path(args.out_root)
    out_root.mkdir(parents=True, exist_ok=True)

    all_stats = {}
    for split in args.splits:
        img_dir = csdd_root / "img" / split
        mask_dir = csdd_root / "ground_truth" / split
        label_out_dir = out_root / "labels" / split

        if not img_dir.exists() or not mask_dir.exists():
            print(f"[SKIP] {split}: missing img/mask dir")
            continue

        print(f"[{split}] converting...")
        stats = convert_split(img_dir, mask_dir, label_out_dir, args.min_area)
        all_stats[split] = stats
        print(f"[{split}] done: {stats['num_images']} images, "
              f"{stats['num_images_zero_boxes']} with zero boxes")

    with open(out_root / "conversion_stats.json", "w") as f:
        json.dump(all_stats, f, indent=2)

    write_data_yaml(out_root, args.splits)

    print("\n=== Summary ===")
    for split, stats in all_stats.items():
        print(f"\n{split}:")
        print(f"  images processed: {stats['num_images']}")
        print(f"  images w/ zero boxes: {stats['num_images_zero_boxes']}")
        print(f"  boxes per class: {stats['total_boxes_per_class']}")
        print(f"  dropped (below min_area={args.min_area}): {stats['dropped_small_total']}")
        print(f"  possible merged-instance boxes (flagged): {stats['possible_merges_total']}")

    print(f"\nLabels written to: {out_root / 'labels'}")
    print(f"data.yaml written to: {out_root / 'data.yaml'}")
    print("\nNOTE: data.yaml assumes you'll also copy/symlink images to "
          f"{out_root / 'images' / '<split>'} — Ultralytics expects images/ and labels/ "
          "to mirror each other.")


if __name__ == "__main__":
    main()
