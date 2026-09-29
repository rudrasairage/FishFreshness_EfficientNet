from pathlib import Path
import json
import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.applications import EfficientNetB0


# ============================================================
# CONFIGURATION
# ============================================================

PROJECT_DIR = Path(r"C:\Users\rq050\FishFreshness_EfficientNet")
DATA_DIR = PROJECT_DIR / "data_split"

MODEL_DIR = PROJECT_DIR / "models"
RESULTS_DIR = PROJECT_DIR / "results"

IMG_SIZE = (224, 224)
BATCH_SIZE = 8
SEED = 42

HEAD_EPOCHS = 12
FINE_TUNE_EPOCHS = 10


# ============================================================
# CREATE OUTPUT DIRECTORIES
# ============================================================

MODEL_DIR.mkdir(exist_ok=True)
RESULTS_DIR.mkdir(exist_ok=True)


# ============================================================
# REPRODUCIBILITY
# ============================================================

tf.keras.utils.set_random_seed(SEED)


print("=" * 70)
print("FISH FRESHNESS - EfficientNetB0")
print("=" * 70)

print("\nTensorFlow:", tf.__version__)
print("Dataset:", DATA_DIR)
print("Image size:", IMG_SIZE)
print("Batch size:", BATCH_SIZE)


# ============================================================
# LOAD DATASETS
# ============================================================

train_dir = DATA_DIR / "train"
val_dir = DATA_DIR / "val"
test_dir = DATA_DIR / "test"


train_ds = tf.keras.utils.image_dataset_from_directory(
    train_dir,
    labels="inferred",
    label_mode="binary",
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=True,
    seed=SEED,
)

val_ds = tf.keras.utils.image_dataset_from_directory(
    val_dir,
    labels="inferred",
    label_mode="binary",
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=False,
)

test_ds = tf.keras.utils.image_dataset_from_directory(
    test_dir,
    labels="inferred",
    label_mode="binary",
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=False,
)


print("\nClass names:", train_ds.class_names)


# ============================================================
# PERFORMANCE PIPELINE
# ============================================================

AUTOTUNE = tf.data.AUTOTUNE

train_ds = train_ds.prefetch(AUTOTUNE)
val_ds = val_ds.prefetch(AUTOTUNE)
test_ds = test_ds.prefetch(AUTOTUNE)


# ============================================================
# DATA AUGMENTATION
# ============================================================

data_augmentation = keras.Sequential(
    [
        layers.RandomFlip(
            "horizontal",
            seed=SEED
        ),

        layers.RandomRotation(
            0.08,
            seed=SEED
        ),

        layers.RandomZoom(
            0.10,
            seed=SEED
        ),

        layers.RandomTranslation(
            height_factor=0.05,
            width_factor=0.05,
            seed=SEED
        ),

        layers.RandomContrast(
            0.10,
            seed=SEED
        ),
    ],
    name="data_augmentation"
)


# ============================================================
# BUILD EfficientNetB0
# ============================================================

inputs = keras.Input(
    shape=(IMG_SIZE[0], IMG_SIZE[1], 3),
    name="image"
)

x = data_augmentation(inputs)

base_model = EfficientNetB0(
    include_top=False,
    weights="imagenet",
    input_shape=(IMG_SIZE[0], IMG_SIZE[1], 3),
)

# Phase 1: freeze pretrained network
base_model.trainable = False

x = base_model(
    x,
    training=False
)

x = layers.GlobalAveragePooling2D(
    name="global_average_pooling"
)(x)

x = layers.BatchNormalization(
    name="classification_batch_norm"
)(x)

x = layers.Dropout(
    0.30,
    name="dropout"
)(x)

outputs = layers.Dense(
    1,
    activation="sigmoid",
    name="freshness"
)(x)

model = keras.Model(
    inputs,
    outputs,
    name="FishFreshness_EfficientNetB0"
)


# ============================================================
# COMPILE - PHASE 1
# ============================================================

model.compile(
    optimizer=keras.optimizers.Adam(
        learning_rate=1e-3
    ),
    loss="binary_crossentropy",
    metrics=[
        keras.metrics.BinaryAccuracy(
            name="accuracy"
        ),
        keras.metrics.Precision(
            name="precision"
        ),
        keras.metrics.Recall(
            name="recall"
        ),
        keras.metrics.AUC(
            name="auc"
        ),
    ],
)


print("\nModel created.")
print("\nTrainable parameters before fine-tuning:")

trainable_params = np.sum(
    [
        np.prod(v.shape)
        for v in model.trainable_weights
    ]
)

print(f"{trainable_params:,}")


# ============================================================
# CALLBACKS - PHASE 1
# ============================================================

head_checkpoint = MODEL_DIR / "best_head.keras"

callbacks_head = [
    keras.callbacks.ModelCheckpoint(
        head_checkpoint,
        monitor="val_auc",
        mode="max",
        save_best_only=True,
        verbose=1,
    ),

    keras.callbacks.EarlyStopping(
        monitor="val_auc",
        mode="max",
        patience=4,
        restore_best_weights=True,
        verbose=1,
    ),

    keras.callbacks.ReduceLROnPlateau(
        monitor="val_loss",
        factor=0.5,
        patience=2,
        min_lr=1e-6,
        verbose=1,
    ),
]


# ============================================================
# PHASE 1 TRAINING
# ============================================================

print("\n")
print("=" * 70)
print("PHASE 1: TRAIN CLASSIFICATION HEAD")
print("=" * 70)

history_head = model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=HEAD_EPOCHS,
    callbacks=callbacks_head,
)


# ============================================================
# LOAD BEST PHASE 1 MODEL
# ============================================================

model = keras.models.load_model(
    head_checkpoint
)


# ============================================================
# PHASE 2 - FINE TUNING
# ============================================================

print("\n")
print("=" * 70)
print("PHASE 2: FINE-TUNING")
print("=" * 70)


# Locate EfficientNet base
base_model = None

for layer in model.layers:

    if isinstance(
        layer,
        keras.Model
    ) and "efficientnet" in layer.name.lower():

        base_model = layer
        break


if base_model is None:
    raise RuntimeError(
        "Could not find EfficientNet base model."
    )


# Start with all layers frozen
base_model.trainable = True

# Freeze most layers.
# Fine-tune only the final portion.
fine_tune_from = max(
    0,
    len(base_model.layers) - 30
)

for i, layer in enumerate(
    base_model.layers
):

    if i < fine_tune_from:

        layer.trainable = False

    else:

        # Keep BatchNormalization frozen.
        if isinstance(
            layer,
            layers.BatchNormalization
        ):
            layer.trainable = False
        else:
            layer.trainable = True


trainable_params = np.sum(
    [
        np.prod(v.shape)
        for v in model.trainable_weights
    ]
)

print(
    f"\nFine-tuning from layer "
    f"{fine_tune_from} / {len(base_model.layers)}"
)

print(
    f"Trainable parameters: "
    f"{trainable_params:,}"
)


# Recompile with very small learning rate
model.compile(
    optimizer=keras.optimizers.Adam(
        learning_rate=1e-5
    ),
    loss="binary_crossentropy",
    metrics=[
        keras.metrics.BinaryAccuracy(
            name="accuracy"
        ),
        keras.metrics.Precision(
            name="precision"
        ),
        keras.metrics.Recall(
            name="recall"
        ),
        keras.metrics.AUC(
            name="auc"
        ),
    ],
)


fine_tune_checkpoint = (
    MODEL_DIR / "best_finetuned.keras"
)


callbacks_finetune = [

    keras.callbacks.ModelCheckpoint(
        fine_tune_checkpoint,
        monitor="val_auc",
        mode="max",
        save_best_only=True,
        verbose=1,
    ),

    keras.callbacks.EarlyStopping(
        monitor="val_auc",
        mode="max",
        patience=4,
        restore_best_weights=True,
        verbose=1,
    ),

    keras.callbacks.ReduceLROnPlateau(
        monitor="val_loss",
        factor=0.5,
        patience=2,
        min_lr=1e-7,
        verbose=1,
    ),
]


history_finetune = model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=FINE_TUNE_EPOCHS,
    callbacks=callbacks_finetune,
)


# ============================================================
# LOAD BEST FINAL MODEL
# ============================================================

model = keras.models.load_model(
    fine_tune_checkpoint
)


# ============================================================
# FINAL TEST EVALUATION
# ============================================================

print("\n")
print("=" * 70)
print("FINAL TEST SET EVALUATION")
print("=" * 70)

test_results = model.evaluate(
    test_ds,
    return_dict=True
)

for name, value in test_results.items():

    print(
        f"{name:12s}: {value:.4f}"
    )


# ============================================================
# SAVE FINAL MODEL
# ============================================================

final_model_path = (
    MODEL_DIR / "fish_freshness_efficientnetb0.keras"
)

model.save(
    final_model_path
)

print(
    f"\nFinal model saved to:\n"
    f"{final_model_path}"
)


# ============================================================
# SAVE CONFIGURATION
# ============================================================

config = {

    "model": "EfficientNetB0",

    "weights": "ImageNet",

    "input_size": [
        IMG_SIZE[0],
        IMG_SIZE[1]
    ],

    "batch_size": BATCH_SIZE,

    "seed": SEED,

    "head_epochs": HEAD_EPOCHS,

    "fine_tune_epochs": FINE_TUNE_EPOCHS,

    "classes": train_ds.class_names,

    "test_results": {
        k: float(v)
        for k, v in test_results.items()
    }
}


config_path = (
    RESULTS_DIR / "training_config.json"
)

with open(
    config_path,
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        config,
        f,
        indent=4
    )


print(
    f"Configuration saved to:\n"
    f"{config_path}"
)


print("\n")
print("=" * 70)
print("TRAINING COMPLETE")
print("=" * 70)