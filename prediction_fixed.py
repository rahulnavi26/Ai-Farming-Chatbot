# ==========================================================
# Plant Disease Prediction - Updated & Modern
# ==========================================================

import tensorflow as tf
import numpy as np
import pickle
import os
import random
from sklearn.metrics import classification_report, confusion_matrix

# -----------------------------
# Paths - UPDATE before running
# -----------------------------
MODEL_PATH = r"C:\job\plant_disease_mobilenetv2.h5"
CLASS_LABELS_PATH = r"C:\job\class_labels.pkl"
TEST_DIR = r"C:\plant disease dataset\test"  # Folder with subfolders for each class

# -----------------------------
# Load trained model
# -----------------------------
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"Model file not found at: {MODEL_PATH}")

model = tf.keras.models.load_model(MODEL_PATH)
print("✅ Model loaded successfully!")

# -----------------------------
# Load class labels
# -----------------------------
if not os.path.exists(CLASS_LABELS_PATH):
    raise FileNotFoundError(f"Class labels file not found at: {CLASS_LABELS_PATH}")

with open(CLASS_LABELS_PATH, "rb") as f:
    class_labels = pickle.load(f)

print(f"✅ Loaded {len(class_labels)} classes.")

# -----------------------------
# Verify test directory
# -----------------------------
if not os.path.exists(TEST_DIR):
    raise FileNotFoundError(f"Test directory not found: {TEST_DIR}")

print(f"📂 Test directory exists: {TEST_DIR}")
print("Folders in test directory:", os.listdir(TEST_DIR))

# -----------------------------
# Filter classes that exist in test folder
# -----------------------------
existing_test_classes = [cls for cls in class_labels if os.path.isdir(os.path.join(TEST_DIR, cls))]
if not existing_test_classes:
    raise Exception("❌ No classes from pickle match test folder names!")

print("📂 Classes in test dataset (matched):", existing_test_classes)

# -----------------------------
# Test a few images per class
# -----------------------------
num_samples_per_class = 5
y_true, y_pred = [], []
total, correct = 0, 0

for cls in existing_test_classes:
    cls_path = os.path.join(TEST_DIR, cls)
    all_images = os.listdir(cls_path)
    
    if not all_images:
        print(f"⚠️  No images in class folder: {cls}")
        continue

    sample_images = random.sample(all_images, min(len(all_images), num_samples_per_class))

    for img_name in sample_images:
        img_path = os.path.join(cls_path, img_name)

        try:
            # Load & preprocess image
            img = tf.keras.utils.load_img(img_path, target_size=(128, 128))  # Match trained input size
            x = tf.keras.utils.img_to_array(img)
            x = np.expand_dims(x, axis=0)
            x /= 255.0

            # Predict
            pred = model.predict(x, verbose=0).flatten()
            predicted_class = class_labels[np.argmax(pred)]

            # Restrict to existing test classes
            if predicted_class not in existing_test_classes:
                predicted_class = "Unknown"

            # Print result
            print(f"🖼️ {img_name} | Actual: {cls} | Predicted: {predicted_class}")

            # Track metrics
            y_true.append(cls)
            y_pred.append(predicted_class)
            total += 1
            if predicted_class == cls:
                correct += 1

        except Exception as e:
            print(f"⚠️  Skipping {img_name} due to error: {e}")

# -----------------------------
# Display final metrics
# -----------------------------
if total > 0:
    print(f"\n✅ Tested {total} images")
    print(f"✅ Correct Predictions: {correct}")
    print(f"✅ Accuracy: {correct / total * 100:.2f}%")
    print("\n📊 Classification Report:\n")
    print(classification_report(y_true, y_pred, zero_division=0))
    print("\n📈 Confusion Matrix:\n")
    print(confusion_matrix(y_true, y_pred))
else:
    print("❌ No images were tested. Check dataset structure and class names.")
