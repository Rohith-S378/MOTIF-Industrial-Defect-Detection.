"""
Convert NEU-DET Pascal VOC XML annotations to YOLO text labels.

The original Kaggle preparation used:
- Repository-provided Validation_* folders as the test split.
- Remaining XML annotations split 85% train / 15% validation.
- Random seed 42.
"""

import argparse
import random
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path


IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".png")


def find_image(directory: Path, stem: str):
    for suffix in IMAGE_EXTENSIONS:
        path = directory / f"{stem}{suffix}"
        if path.exists():
            return path
    return None


def convert_one(xml_path: Path, image_path: Path, out_image_dir: Path,
                out_label_dir: Path, class_to_id: dict):
    root = ET.parse(xml_path).getroot()
    size = root.find("size")
    if size is None:
        raise ValueError(f"Annotation has no <size>: {xml_path}")

    width_text = size.findtext("width")
    height_text = size.findtext("height")
    if width_text is None or height_text is None:
        raise ValueError(f"Annotation has incomplete image size: {xml_path}")

    width = int(width_text)
    height = int(height_text)
    lines = []

    for obj in root.findall("object"):
        name_node = obj.find("name")
        box_node = obj.find("bndbox")
        if name_node is None or box_node is None:
            continue

        class_name = name_node.text.strip()
        if class_name not in class_to_id:
            raise ValueError(
                f"Unknown class {class_name!r} in {xml_path}"
            )

        xmin = float(box_node.findtext("xmin"))
        ymin = float(box_node.findtext("ymin"))
        xmax = float(box_node.findtext("xmax"))
        ymax = float(box_node.findtext("ymax"))

        cx = (xmin + xmax) / 2.0 / width
        cy = (ymin + ymax) / 2.0 / height
        box_width = (xmax - xmin) / width
        box_height = (ymax - ymin) / height

        lines.append(
            f"{class_to_id[class_name]} "
            f"{cx:.6f} {cy:.6f} {box_width:.6f} {box_height:.6f}"
        )

    stem = xml_path.stem
    suffix = ".jpg"
    shutil.copy2(image_path, out_image_dir / f"{stem}{suffix}")
    (out_label_dir / f"{stem}.txt").write_text(
        "\n".join(lines),
        encoding="utf-8",
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source_root", required=True)
    parser.add_argument("--out_root", required=True)
    parser.add_argument("--train_fraction", type=float, default=0.85)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    if not 0.0 < args.train_fraction < 1.0:
        raise ValueError("--train_fraction must be between 0 and 1")

    source_root = Path(args.source_root)
    out_root = Path(args.out_root)

    annotation_dir = source_root / "ANNOTATIONS"
    image_dir = source_root / "IMAGES"
    test_annotation_dir = source_root / "Validation_Annotations"
    test_image_dir = source_root / "Validation_Images"

    required_dirs = [
        annotation_dir,
        image_dir,
        test_annotation_dir,
        test_image_dir,
    ]
    missing = [str(path) for path in required_dirs if not path.exists()]
    if missing:
        raise FileNotFoundError(
            "Missing expected NEU-DET directories:\n" + "\n".join(missing)
        )

    xml_files = sorted(annotation_dir.glob("*.xml"))
    test_xml_files = sorted(test_annotation_dir.glob("*.xml"))
    if not xml_files:
        raise FileNotFoundError(f"No XML files found in {annotation_dir}")
    if not test_xml_files:
        raise FileNotFoundError(f"No test XML files found in {test_annotation_dir}")

    classes = set()
    for xml_path in xml_files:
        root = ET.parse(xml_path).getroot()
        for obj in root.findall("object"):
            name_node = obj.find("name")
            if name_node is not None and name_node.text:
                classes.add(name_node.text.strip())

    class_names = sorted(classes)
    class_to_id = {name: index for index, name in enumerate(class_names)}

    for split in ("train", "val", "test"):
        (out_root / "images" / split).mkdir(parents=True, exist_ok=True)
        (out_root / "labels" / split).mkdir(parents=True, exist_ok=True)

    test_stems = {path.stem for path in test_xml_files}
    remaining = [
        path for path in xml_files
        if path.stem not in test_stems
    ]

    rng = random.Random(args.seed)
    rng.shuffle(remaining)
    train_count = int(len(remaining) * args.train_fraction)
    train_xml_files = remaining[:train_count]
    val_xml_files = remaining[train_count:]

    for xml_path in test_xml_files:
        image_path = find_image(test_image_dir, xml_path.stem)
        if image_path is not None:
            convert_one(
                xml_path,
                image_path,
                out_root / "images" / "test",
                out_root / "labels" / "test",
                class_to_id,
            )

    for xml_path in train_xml_files:
        image_path = find_image(image_dir, xml_path.stem)
        if image_path is not None:
            convert_one(
                xml_path,
                image_path,
                out_root / "images" / "train",
                out_root / "labels" / "train",
                class_to_id,
            )

    for xml_path in val_xml_files:
        image_path = find_image(image_dir, xml_path.stem)
        if image_path is not None:
            convert_one(
                xml_path,
                image_path,
                out_root / "images" / "val",
                out_root / "labels" / "val",
                class_to_id,
            )

    yaml_text = "\n".join([
        f"path: {out_root.resolve()}",
        "train: images/train",
        "val: images/val",
        "test: images/test",
        "",
        f"nc: {len(class_names)}",
        f"names: {class_names}",
        "",
    ])
    (out_root / "data.yaml").write_text(yaml_text, encoding="utf-8")

    print("Classes:", class_names)
    print(
        "train:", len(train_xml_files),
        "val:", len(val_xml_files),
        "test:", len(test_xml_files),
    )
    print("data.yaml:", out_root / "data.yaml")


if __name__ == "__main__":
    main()
