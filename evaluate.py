from pathlib import Path
import numpy as np
import pandas as pd
import tensorflow as tf
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    roc_auc_score,
)

# ============================================================
# PATHS
# ============================================================

PROJECT_DIR = Path(r"C:\Users\rq050\FishFreshness_EfficientNet")

MODEL_PATH = (
    PROJECT_DIR
    / "models"
    / "fish_freshness_efficientnetb0.keras"
)

TEST_DIR = PROJECT_DIR / "data_split" / "test"

IMG_SIZE = (224, 224)
BATCH_SIZE = 8


# ============================================================
# LOAD MODEL
# ============================================================

print("=" * 70)
print("FISH FRESHNESS - FINAL MODEL EVALUATION")
print("=" * 70)

print("\nLoading model...")

model = tf.keras.models.load_model(MODEL_PATH)

print("Model loaded successfully.")


# ============================================================
# LOAD TEST DATA
# ============================================================

test_ds = tf.keras.utils.image_dataset_from_directory(
    TEST_DIR,
    labels="inferred",
    label_mode="binary",
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=False,
)

class_names = test_ds.class_names

print("\nClass names:", class_names)

# IMPORTANT:
# image_dataset_from_directory sorts alphabetically:
# Fresh = 0
# NonFresh = 1


# ============================================================
# GET TRUE LABELS AND PREDICTIONS
# ============================================================

true_labels = []
predicted_probabilities = []
image_paths = []

# Get image paths directly in the same sorted order
valid_extensions = {
    ".jpg",
    ".jpeg",
    ".png",
    ".bmp",
    ".webp",
}

for class_index, class_name in enumerate(class_names):

    class_dir = TEST_DIR / class_name

    files = sorted(
        [
            p
            for p in class_dir.iterdir()
            if p.suffix.lower() in valid_extensions
        ]
    )

    image_paths.extend(files)

for images, labels in test_ds:

    probabilities = model.predict(
        images,
        verbose=0
    )

    true_labels.extend(
        labels.numpy().astype(int).flatten()
    )

    predicted_probabilities.extend(
        probabilities.flatten()
    )


true_labels = np.array(true_labels)
predicted_probabilities = np.array(
    predicted_probabilities
)

predicted_labels = (
    predicted_probabilities >= 0.5
).astype(int)


# ============================================================
# CONFUSION MATRIX
# ============================================================

cm = confusion_matrix(
    true_labels,
    predicted_labels
)

print("\n")
print("=" * 70)
print("CONFUSION MATRIX")
print("=" * 70)

print("\n                 Predicted")
print("              Fresh  NonFresh")
print(
    f"Actual Fresh    {cm[0,0]:3d}      {cm[0,1]:3d}"
)
print(
    f"Actual NonFresh {cm[1,0]:3d}      {cm[1,1]:3d}"
)


# ============================================================
# CLASSIFICATION REPORT
# ============================================================

print("\n")
print("=" * 70)
print("CLASSIFICATION REPORT")
print("=" * 70)

report = classification_report(
    true_labels,
    predicted_labels,
    target_names=class_names,
    digits=4,
)

print(report)


# ============================================================
# AUC
# ============================================================

auc = roc_auc_score(
    true_labels,
    predicted_probabilities
)

print(f"ROC-AUC: {auc:.4f}")


# ============================================================
# FIND WRONG PREDICTIONS
# ============================================================

wrong_indices = np.where(
    true_labels != predicted_labels
)[0]

print("\n")
print("=" * 70)
print("MISCLASSIFIED TEST IMAGES")
print("=" * 70)

print(
    f"\nWrong predictions: "
    f"{len(wrong_indices)} / {len(true_labels)}"
)

for index in wrong_indices:

    actual = class_names[
        true_labels[index]
    ]

    predicted = class_names[
        predicted_labels[index]
    ]

    probability = predicted_probabilities[index]

    print("\nImage:")
    print(image_paths[index])

    print(f"Actual:    {actual}")
    print(f"Predicted: {predicted}")
    print(
        f"NonFresh probability: "
        f"{probability:.4f}"
    )


# ============================================================
# SAVE RESULTS CSV
# ============================================================

results = []

for i in range(len(true_labels)):

    actual = class_names[
        true_labels[i]
    ]

    predicted = class_names[
        predicted_labels[i]
    ]

    probability = predicted_probabilities[i]

    results.append({
        "image": str(image_paths[i]),
        "actual": actual,
        "predicted": predicted,
        "nonfresh_probability": float(
            probability
        ),
        "correct": (
            actual == predicted
        ),
    })


results_df = pd.DataFrame(results)

results_path = (
    PROJECT_DIR
    / "results"
    / "test_predictions.csv"
)

results_df.to_csv(
    results_path,
    index=False
)

print("\nPrediction results saved to:")
print(results_path)

print("\n")
print("=" * 70)
print("EVALUATION COMPLETE")
print("=" * 70)