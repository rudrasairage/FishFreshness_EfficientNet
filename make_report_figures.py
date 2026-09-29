import os
import numpy as np
import tensorflow as tf
import matplotlib.pyplot as plt

from sklearn.metrics import (
    confusion_matrix,
    ConfusionMatrixDisplay,
    roc_curve,
    auc
)

# ============================================================
# PATHS
# ============================================================

BASE_DIR = r"C:\Users\rq050\FishFreshness_EfficientNet"
MODEL_PATH = os.path.join(BASE_DIR, "models", "fish_freshness_efficientnetb0.keras")
TEST_DIR = os.path.join(BASE_DIR, "data_split", "test")
RESULTS_DIR = os.path.join(BASE_DIR, "results")

os.makedirs(RESULTS_DIR, exist_ok=True)

# ============================================================
# LOAD MODEL
# ============================================================

print("=" * 70)
print("CREATING FINAL PROJECT FIGURES")
print("=" * 70)

print("\nLoading model...")
model = tf.keras.models.load_model(MODEL_PATH)
print("Model loaded successfully.")

# ============================================================
# LOAD TEST DATA
# ============================================================

test_ds = tf.keras.utils.image_dataset_from_directory(
    TEST_DIR,
    image_size=(224, 224),
    batch_size=8,
    shuffle=False
)

class_names = test_ds.class_names

print("\nClass names:", class_names)

# ============================================================
# GET TRUE LABELS AND PREDICTIONS
# ============================================================

y_true = []
y_prob = []

for images, labels in test_ds:
    probabilities = model.predict(images, verbose=0).ravel()

    y_true.extend(labels.numpy())
    y_prob.extend(probabilities)

y_true = np.array(y_true)
y_prob = np.array(y_prob)

y_pred = (y_prob >= 0.5).astype(int)

# ============================================================
# CONFUSION MATRIX
# ============================================================

cm = confusion_matrix(y_true, y_pred)

print("\nConfusion Matrix:")
print(cm)

fig, ax = plt.subplots(figsize=(7, 6))

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=class_names
)

disp.plot(ax=ax, values_format="d", cmap="Blues", colorbar=False)

ax.set_title("EfficientNetB0 - Confusion Matrix")
ax.set_xlabel("Predicted Label")
ax.set_ylabel("True Label")

plt.tight_layout()

cm_path = os.path.join(RESULTS_DIR, "confusion_matrix.png")
plt.savefig(cm_path, dpi=300, bbox_inches="tight")
plt.close()

print("\nSaved:")
print(cm_path)

# ============================================================
# ROC CURVE
# ============================================================

fpr, tpr, thresholds = roc_curve(y_true, y_prob)
roc_auc = auc(fpr, tpr)

fig, ax = plt.subplots(figsize=(7, 6))

ax.plot(
    fpr,
    tpr,
    linewidth=2,
    label=f"EfficientNetB0 (AUC = {roc_auc:.4f})"
)

ax.plot(
    [0, 1],
    [0, 1],
    linestyle="--",
    linewidth=1
)

ax.set_xlabel("False Positive Rate")
ax.set_ylabel("True Positive Rate")
ax.set_title("EfficientNetB0 - ROC Curve")
ax.legend(loc="lower right")
ax.grid(True, alpha=0.3)

plt.tight_layout()

roc_path = os.path.join(RESULTS_DIR, "roc_curve.png")
plt.savefig(roc_path, dpi=300, bbox_inches="tight")
plt.close()

print("Saved:")
print(roc_path)

# ============================================================
# TRAINING ACCURACY CURVES
# ============================================================

# Values recorded from the completed training run.

phase1_train_acc = [
    0.8571,
    0.9679,
    0.9857,
    0.9857,
    0.9929
]

phase1_val_acc = [
    0.9833,
    1.0000,
    1.0000,
    1.0000,
    1.0000
]

phase2_train_acc = [
    0.9464,
    0.9786,
    0.9714,
    0.9357,
    0.9714
]

phase2_val_acc = [
    0.9833,
    0.9833,
    0.9833,
    1.0000,
    1.0000
]

epochs1 = np.arange(1, 6)
epochs2 = np.arange(6, 11)

train_acc = phase1_train_acc + phase2_train_acc
val_acc = phase1_val_acc + phase2_val_acc

epochs = np.arange(1, 11)

fig, ax = plt.subplots(figsize=(8, 6))

ax.plot(
    epochs,
    train_acc,
    marker="o",
    linewidth=2,
    label="Training Accuracy"
)

ax.plot(
    epochs,
    val_acc,
    marker="o",
    linewidth=2,
    label="Validation Accuracy"
)

ax.axvline(
    5.5,
    linestyle="--",
    linewidth=1,
    label="Fine-tuning begins"
)

ax.set_xlabel("Epoch")
ax.set_ylabel("Accuracy")
ax.set_title("EfficientNetB0 - Training and Validation Accuracy")
ax.set_ylim(0.8, 1.02)
ax.set_xticks(epochs)
ax.legend()
ax.grid(True, alpha=0.3)

plt.tight_layout()

accuracy_path = os.path.join(
    RESULTS_DIR,
    "training_validation_accuracy.png"
)

plt.savefig(
    accuracy_path,
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Saved:")
print(accuracy_path)

# ============================================================
# FINAL METRICS FILE
# ============================================================

accuracy = np.mean(y_true == y_pred)

tn, fp, fn, tp = cm.ravel()

precision_fresh = tn / (tn + fn) if (tn + fn) else 0
recall_fresh = tn / (tn + fp) if (tn + fp) else 0

precision_nonfresh = tp / (tp + fp) if (tp + fp) else 0
recall_nonfresh = tp / (tp + fn) if (tp + fn) else 0

metrics_text = f"""
FISH FRESHNESS CLASSIFICATION
EfficientNetB0

Test set size: {len(y_true)}

Accuracy: {accuracy:.4f}
ROC-AUC: {roc_auc:.4f}

Confusion Matrix:
                Predicted
              Fresh  NonFresh
Actual Fresh    {tn:3d}      {fp:3d}
Actual NonFresh {fn:3d}      {tp:3d}

Fresh:
  Precision: {precision_fresh:.4f}
  Recall:    {recall_fresh:.4f}

NonFresh:
  Precision: {precision_nonfresh:.4f}
  Recall:    {recall_nonfresh:.4f}

Correct predictions: {np.sum(y_true == y_pred)}
Incorrect predictions: {np.sum(y_true != y_pred)}
"""

metrics_path = os.path.join(
    RESULTS_DIR,
    "final_metrics.txt"
)

with open(metrics_path, "w", encoding="utf-8") as f:
    f.write(metrics_text.strip())

print("Saved:")
print(metrics_path)

# ============================================================
# COMPLETE
# ============================================================

print("\n" + "=" * 70)
print("FINAL FIGURES CREATED SUCCESSFULLY")
print("=" * 70)

print("\nFiles created in:")
print(RESULTS_DIR)

print("\n1. confusion_matrix.png")
print("2. roc_curve.png")
print("3. training_validation_accuracy.png")
print("4. final_metrics.txt")

print("\nNo model training was performed.")