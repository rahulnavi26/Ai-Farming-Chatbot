import os
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras import layers, models
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau
import matplotlib.pyplot as plt

# -------------------------------
# Dataset Paths
# -------------------------------
dataset_path = r"C:\organized_plant_dataset"
train_dir = os.path.join(dataset_path, "train")
val_dir = os.path.join(dataset_path, "validation")

# -------------------------------
# Check TensorFlow and Devices
# -------------------------------
print("TensorFlow version:", tf.__version__)
print("Devices available:", tf.config.list_physical_devices())

# -------------------------------
# Configuration
# -------------------------------
IMAGE_SIZE = (128, 128)
BATCH_SIZE = 16
EPOCHS = 50        # Increase epochs for better fine-tuning
LEARNING_RATE = 0.00005  # Lower LR for fine-tuning
MODEL_SAVE_PATH = "plant_disease_mobilenetv2.h5"

# -------------------------------
# Data Preparation
# -------------------------------
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=40,
    width_shift_range=0.2,
    height_shift_range=0.2,
    shear_range=0.2,
    zoom_range=0.2,
    horizontal_flip=True,
    fill_mode='nearest'
)

val_datagen = ImageDataGenerator(rescale=1./255)

train_gen = train_datagen.flow_from_directory(
    train_dir,
    target_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical'
)

val_gen = val_datagen.flow_from_directory(
    val_dir,
    target_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical'
)

num_classes = len(train_gen.class_indices)
print(f"✅ Found {num_classes} classes.")

# -------------------------------
# Model: MobileNetV2
# -------------------------------
base_model = MobileNetV2(
    weights="imagenet",
    include_top=False,
    input_shape=(IMAGE_SIZE[0], IMAGE_SIZE[1], 3)
)

# Unfreeze top layers for fine-tuning
for layer in base_model.layers[:-30]:  # Freeze first layers, unfreeze last 30
    layer.trainable = False
for layer in base_model.layers[-30:]:
    layer.trainable = True

model = models.Sequential([
    base_model,
    layers.GlobalAveragePooling2D(),
    layers.Dropout(0.2),  # Slightly lower dropout
    layers.Dense(num_classes, activation="softmax")
])

model.compile(
    optimizer=Adam(learning_rate=LEARNING_RATE),
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

model.summary()

# -------------------------------
# Callbacks
# -------------------------------
checkpoint = ModelCheckpoint(
    MODEL_SAVE_PATH,
    monitor="val_accuracy",
    save_best_only=True,
    mode="max",
    verbose=1
)

early_stopping = EarlyStopping(
    monitor="val_accuracy",
    patience=8,  # Increase patience for fine-tuning
    restore_best_weights=True
)

reduce_lr = ReduceLROnPlateau(
    monitor="val_loss",
    factor=0.3,
    patience=4,
    verbose=1,
    min_lr=1e-6
)

# -------------------------------
# Training
# -------------------------------
history = model.fit(
    train_gen,
    validation_data=val_gen,
    epochs=EPOCHS,
    callbacks=[checkpoint, early_stopping, reduce_lr],
    verbose=1
)

# -------------------------------
# Save final model
# -------------------------------
model.save(MODEL_SAVE_PATH)
print(f"✅ Model saved as {MODEL_SAVE_PATH}")

# -------------------------------
# Plot accuracy & loss
# -------------------------------
plt.figure(figsize=(10, 5))
plt.plot(history.history["accuracy"], label="Train Acc")
plt.plot(history.history["val_accuracy"], label="Val Acc")
plt.title("Training & Validation Accuracy")
plt.xlabel("Epochs")
plt.ylabel("Accuracy")
plt.legend()
plt.grid(True)
plt.savefig("mobilenetv2_accuracy_plot.png")
plt.show()

plt.figure(figsize=(10, 5))
plt.plot(history.history["loss"], label="Train Loss")
plt.plot(history.history["val_loss"], label="Val Loss")
plt.title("Training & Validation Loss")
plt.xlabel("Epochs")
plt.ylabel("Loss")
plt.legend()
plt.grid(True)
plt.savefig("mobilenetv2_loss_plot.png")
plt.show()

print("✅ Training Complete!")

loss, acc = model.evaluate(val_gen)
print(f"Validation Accuracy: {acc*100:.2f}%")
print(f"Validation Loss: {loss:.4f}")

