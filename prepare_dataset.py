from pathlib import Path
from collections import Counter
from PIL import Image
from sklearn.model_selection import train_test_split
import shutil
import csv

# ============================================================
# CONFIGURATION
# ============================================================

SOURCE_DIR = Path(r"C:\Users\rq050\Downloads\archive\Datasets")
PROJECT_DIR = Path(r"C:\Users\rq050\FishFreshness_EfficientNet")
OUTPUT_DIR = PROJECT_DIR / "data_split"

SEED = 42

IMAGE_EXTENSIONS = {
    ".jpg", ".jpeg", ".png", ".bmp", ".webp"
}

# ============================================================
# FIND IMAGES
# ============================================================

records = []

print("=" * 60)
print("FISH FRESHNESS DATASET PREPARATION")
print("=" * 60)

print(f"\nSource: {SOURCE_DIR}")
print(f"Output: {OUTPUT_DIR}")

if not SOURCE_DIR.exists():
    raise FileNotFoundError(f"Dataset not found: {SOURCE_DIR}")

for species_dir in sorted(SOURCE_DIR.iterdir()):

    if not species_dir.is_dir():
        continue

    species = species_dir.name

    for freshness_dir in sorted(species_dir.iterdir()):

        if not freshness_dir.is_dir():
            continue

        freshness = freshness_dir.name

        if freshness not in {"Fresh", "NonFresh"}:
            continue

        for image_path in sorted(freshness_dir.iterdir()):

            if image_path.suffix.lower() not in IMAGE_EXTENSIONS:
                continue

            records.append({
                "source": str(image_path),
                "species": species,
                "freshness": freshness,
                "filename": image_path.name
            })

print(f"\nImages found: {len(records)}")

# ============================================================
# CHECK IMAGE FILES
# ============================================================

print("\nChecking images...")

valid_records = []
bad_images = []

for i, record in enumerate(records, start=1):

    path = Path(record["source"])

    try:
        with Image.open(path) as img:
            img.verify()

        # Open again after verify() because verify() invalidates
        # the image object.
        with Image.open(path) as img:
            width, height = img.size
            mode = img.mode

        record["width"] = width
        record["height"] = height
        record["mode"] = mode

        valid_records.append(record)

    except Exception as e:
        bad_images.append((str(path), str(e)))

print(f"Valid images: {len(valid_records)}")
print(f"Bad images:   {len(bad_images)}")

if bad_images:
    print("\nBAD IMAGES:")
    for path, error in bad_images:
        print(path)
        print("  ", error)

# ============================================================
# SHOW DATASET COUNTS
# ============================================================

print("\nOriginal dataset distribution:")

counts = Counter(
    (r["species"], r["freshness"])
    for r in valid_records
)

for species in sorted({r["species"] for r in valid_records}):
    for freshness in ["Fresh", "NonFresh"]:
        print(
            f"  {species:15s} {freshness:10s}: "
            f"{counts[(species, freshness)]}"
        )

# ============================================================
# CREATE REPRODUCIBLE 70/15/15 SPLIT
# ============================================================

# We stratify by the combination of species + freshness.
# This keeps all four groups represented in each split.

for r in valid_records:
    r["stratify_group"] = f"{r['species']}_{r['freshness']}"

indices = list(range(len(valid_records)))
groups = [r["stratify_group"] for r in valid_records]

train_indices, temp_indices = train_test_split(
    indices,
    test_size=0.30,
    random_state=SEED,
    stratify=groups
)

temp_groups = [groups[i] for i in temp_indices]

val_indices, test_indices = train_test_split(
    temp_indices,
    test_size=0.50,
    random_state=SEED,
    stratify=temp_groups
)

split_map = {}

for i in train_indices:
    split_map[i] = "train"

for i in val_indices:
    split_map[i] = "val"

for i in test_indices:
    split_map[i] = "test"

for i, record in enumerate(valid_records):
    record["split"] = split_map[i]

print("\nSplit sizes:")
print(f"  Train:      {len(train_indices)}")
print(f"  Validation: {len(val_indices)}")
print(f"  Test:       {len(test_indices)}")

# ============================================================
# CREATE OUTPUT DIRECTORIES
# ============================================================

if OUTPUT_DIR.exists():
    print("\nRemoving previous data_split directory...")
    shutil.rmtree(OUTPUT_DIR)

for split in ["train", "val", "test"]:
    for freshness in ["Fresh", "NonFresh"]:
        (OUTPUT_DIR / split / freshness).mkdir(
            parents=True,
            exist_ok=True
        )

# ============================================================
# COPY IMAGES
# ============================================================

print("\nCopying images...")

for record in valid_records:

    source = Path(record["source"])
    split = record["split"]
    freshness = record["freshness"]

    destination_dir = OUTPUT_DIR / split / freshness

    destination = destination_dir / source.name

    # Prevent accidental filename collision.
    if destination.exists():
        destination = destination_dir / (
            f"{record['species']}_{source.name}"
        )

    shutil.copy2(source, destination)

print("Copy complete.")

# ============================================================
# SAVE MANIFEST
# ============================================================

manifest_path = OUTPUT_DIR / "dataset_manifest.csv"

with open(
    manifest_path,
    "w",
    newline="",
    encoding="utf-8"
) as f:

    fieldnames = [
        "source",
        "species",
        "freshness",
        "filename",
        "width",
        "height",
        "mode",
        "split"
    ]

    writer = csv.DictWriter(
        f,
        fieldnames=fieldnames
    )

    writer.writeheader()

    for record in valid_records:
        writer.writerow({
            key: record[key]
            for key in fieldnames
        })

print(f"\nManifest saved to:")
print(manifest_path)

# ============================================================
# FINAL DISTRIBUTION CHECK
# ============================================================

print("\nFinal split distribution:")

split_counts = Counter(
    (r["split"], r["freshness"])
    for r in valid_records
)

for split in ["train", "val", "test"]:
    print(
        f"  {split:5s} | "
        f"Fresh: {split_counts[(split, 'Fresh')]:3d} | "
        f"NonFresh: {split_counts[(split, 'NonFresh')]:3d}"
    )

print("\n" + "=" * 60)
print("DATASET PREPARATION COMPLETE")
print("=" * 60)