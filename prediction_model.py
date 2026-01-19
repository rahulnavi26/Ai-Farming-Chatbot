import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
import pickle
import os
from sklearn.metrics import classification_report, confusion_matrix

# -----------------------------
# Paths
# -----------------------------
MODEL_PATH = r"C:\job\plant_disease_mobilenetv2.h5"
LABELS_PATH = r"C:\job\class_labels.pkl"
TEST_DIR = r"C:\plant disease dataset\test"

# -----------------------------
# Load model
# -----------------------------
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"❌ Model not found at: {MODEL_PATH}")

model = load_model(MODEL_PATH)
print("✅ Model loaded successfully!")

# Automatically detect input size
input_height, input_width = model.input_shape[1:3]
print(f"📌 Model expects input size: {input_height}x{input_width}x3")

# -----------------------------
# Load class labels
# -----------------------------
if not os.path.exists(LABELS_PATH):
    raise FileNotFoundError(f"❌ Class label file not found at: {LABELS_PATH}")

with open(LABELS_PATH, "rb") as f:
    class_labels = pickle.load(f)

print(f"📂 Loaded {len(class_labels)} class labels.")

# -----------------------------
# Preprocessing function
# -----------------------------
def preprocess_image(img_path):
    """Load and preprocess an image for your trained model"""
    img = image.load_img(img_path, target_size=(input_height, input_width))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array /= 255.0  # normalize if done during training
    return img_array

# -----------------------------
# Evaluate model on test set
# -----------------------------
y_true = []
y_pred = []
total = 0
correct = 0

for cls in sorted(os.listdir(TEST_DIR)):
    cls_path = os.path.join(TEST_DIR, cls)
    if not os.path.isdir(cls_path):
        continue

    for img_name in os.listdir(cls_path):
        img_path = os.path.join(cls_path, img_name)
        try:
            img_array = preprocess_image(img_path)
        except Exception as e:
            print(f"⚠️ Skipping {img_name}: {e}")
            continue

        preds = model.predict(img_array, verbose=0)
        predicted_class = class_labels[np.argmax(preds)]

        y_true.append(cls)
        y_pred.append(predicted_class)
        total += 1
        if predicted_class == cls:
            correct += 1

        print(f"🖼️ {img_name} | Actual: {cls} | Predicted: {predicted_class}")

# -----------------------------
# Results
# -----------------------------
accuracy = (correct / total) * 100 if total > 0 else 0
print(f"\n✅ Tested {total} images")
print(f"✅ Correct Predictions: {correct}")
print(f"✅ Accuracy: {accuracy:.2f}%")

# -----------------------------
# Classification Report
# -----------------------------
print("\n📊 Classification Report:\n")
print(classification_report(y_true, y_pred, zero_division=0))

print("\n📈 Confusion Matrix:\n")
print(confusion_matrix(y_true, y_pred))
