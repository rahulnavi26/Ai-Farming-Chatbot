# ==========================================================
# Plant Disease Classification: Dataset Prep + CNN Training
# ==========================================================

import os
import pickle
from PIL import Image
import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping

# -----------------------------
# Paths and Parameters
# -----------------------------
TRAIN_DIR = r"C:\plant disease dataset\train"
TEST_DIR = r"C:\plant disease dataset\test"
CLASS_LABELS_PATH = r"C:\job\class_labels.pkl"
IMG_HEIGHT = 224
IMG_WIDTH = 224
BATCH_SIZE = 32
EPOCHS = 50

# -----------------------------
# Load class labels
# -----------------------------
with open(CLASS_LABELS_PATH, "rb") as f:
    train_classes = pickle.load(f)
NUM_CLASSES = len(train_classes)
print(f"✅ Loaded {NUM_CLASSES} classes from {CLASS_LABELS_PATH}\n")

# -----------------------------
# Normalize names helper
# -----------------------------
def normalize_name(name):
    return " ".join(name.lower().replace("_", " ").strip().split())

# -----------------------------
# Dataset Folder Cleanup & Placeholder Images
# -----------------------------
def prepare_dataset_folders(dataset_dir, class_labels):
    # List folders
    folders = [f for f in os.listdir(dataset_dir) if os.path.isdir(os.path.join(dataset_dir, f))]
    cleaned_folders = []

    for folder in folders:
        old_path = os.path.join(dataset_dir, folder)
        clean_name = " ".join(folder.replace("_", " ").strip().split())
        clean_path = os.path.join(dataset_dir, clean_name)

        if folder != clean_name and not os.path.exists(clean_path):
            os.rename(old_path, clean_path)
            print(f"📝 Cleaned folder name: '{folder}' -> '{clean_name}'")

        cleaned_folders.append(clean_name)

    # Identify missing folders and create them
    normalized_folders = {normalize_name(f): f for f in cleaned_folders}
    missing_folders = [cls for cls in class_labels if normalize_name(cls) not in normalized_folders]

    for cls in missing_folders:
        folder_path = os.path.join(dataset_dir, cls)
        os.makedirs(folder_path, exist_ok=True)
        print(f"✅ Created missing folder '{cls}'")

    # Add placeholder images to empty folders
    for folder in cleaned_folders + missing_folders:
        folder_path = os.path.join(dataset_dir, folder)
        placeholder_path = os.path.join(folder_path, "placeholder.jpg")
        if len(os.listdir(folder_path)) == 0 and not os.path.exists(placeholder_path):
            img = Image.new("RGB", (IMG_HEIGHT, IMG_WIDTH), color=(255, 255, 255))
            img.save(placeholder_path)
            print(f"🖼️ Added placeholder image in '{folder}'")

    return dataset_dir

# Prepare train and test datasets
prepare_dataset_folders(TRAIN_DIR, train_classes)
prepare_dataset_folders(TEST_DIR, train_classes)

# -----------------------------
# Data Generators
# -----------------------------
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=20,
    zoom_range=0.2,
    width_shift_range=0.2,
    height_shift_range=0.2,
    horizontal_flip=True,
    validation_split=0.2
)

test_datagen = ImageDataGenerator(rescale=1./255)

train_generator = train_datagen.flow_from_directory(
    TRAIN_DIR,
    target_size=(IMG_HEIGHT, IMG_WIDTH),
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    subset='training'
)

validation_generator = train_datagen.flow_from_directory(
    TRAIN_DIR,
    target_size=(IMG_HEIGHT, IMG_WIDTH),
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    subset='validation'
)

test_generator = test_datagen.flow_from_directory(
    TEST_DIR,
    target_size=(IMG_HEIGHT, IMG_WIDTH),
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    shuffle=False
)

# -----------------------------
# Build CNN Model
# -----------------------------
model = Sequential([
    Conv2D(32, (3,3), activation='relu', input_shape=(IMG_HEIGHT, IMG_WIDTH, 3)),
    MaxPooling2D(2,2),
    Conv2D(64, (3,3), activation='relu'),
    MaxPooling2D(2,2),
    Conv2D(128, (3,3), activation='relu'),
    MaxPooling2D(2,2),
    Flatten(),
    Dense(256, activation='relu'),
    Dropout(0.5),
    Dense(NUM_CLASSES, activation='softmax')
])

model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
model.summary()

# -----------------------------
# Callbacks
# -----------------------------
checkpoint = ModelCheckpoint(
    'best_model.h5', monitor='val_accuracy', save_best_only=True, verbose=1
)
early_stop = EarlyStopping(monitor='val_accuracy', patience=10, restore_best_weights=True)

# -----------------------------
# Train Model
# -----------------------------
history = model.fit(
    train_generator,
    validation_data=validation_generator,
    epochs=EPOCHS,
    callbacks=[checkpoint, early_stop]
)

# -----------------------------
# Evaluate Model
# -----------------------------
test_loss, test_acc = model.evaluate(test_generator)
print(f"\n✅ Test Accuracy: {test_acc*100:.2f}%")

# -----------------------------
# Predict on Test Data
# -----------------------------
preds = model.predict(test_generator)
pred_classes = np.argmax(preds, axis=1)

# Map indices to class labels
class_indices = {v: k for k, v in train_generator.class_indices.items()}
pred_labels = [class_indices[i] for i in pred_classes]

# Print first 10 predictions
print("\n📝 Sample Predictions:")
for i, label in enumerate(pred_labels[:10]):
    print(f"Image {i+1}: Predicted -> {label}")
