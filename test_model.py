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
LABELS_PATH = r"C:\job\class_labels.pkl"  # Adjust if your file is elsewhere
TEST_DIR = r"C:\plant disease dataset\test"

# -----------------------------
# Load trained model
# -----------------------------
try:
    model = load_model(MODEL_PATH)
    print("✅ Model loaded successfully!")
    print(f"📐 Model input shape: {model.input_shape}")
except Exception as e:
    print(f"❌ Failed to load model: {e}")
    exit()

# -----------------------------
# Load class labels
# -----------------------------
if not os.path.exists(LABELS_PATH):
    print(f"❌ Class labels file not found: {LABELS_PATH}")
    exit()

with open(LABELS_PATH, "rb") as f:
    class_labels = pickle.load(f)

# Handle dict or list label format
if isinstance(class_labels, dict):
    if 0 in class_labels.keys():
        class_labels = list(class_labels.values())
    elif "0" in class_labels.keys():
        class_labels = list(class_labels.values())
    else:
        class_labels = list(class_labels.keys())

print(f"✅ Loaded {len(class_labels)} class labels: {class_labels}")

# -----------------------------
# Function to predict a single image
# -----------------------------
def predict_image(img_path):
    try:
        target_size = (model.input_shape[1], model.input_shape[2])
        img = image.load_img(img_path, target_size=target_size)
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0) / 255.0
        preds = model.predict(img_array, verbose=0)
        predicted_index = np.argmax(preds)
        predicted_class = class_labels[predicted_index]
        confidence = float(np.max(preds) * 100)
        return predicted_class, confidence
    except Exception as e:
        print(f"❌ Error processing {img_path}: {e}")
        return None, None

# -----------------------------
# Test on all images in test directory
# -----------------------------
if not os.path.exists(TEST_DIR):
    print(f"❌ Test directory does not exist: {TEST_DIR}")
    exit()

y_true = []
y_pred = []
image_count = 0

for subdir, dirs, files in os.walk(TEST_DIR):
    for file in files:
        if file.lower().endswith(('.png', '.jpg', '.jpeg')):
            img_path = os.path.join(subdir, file)
            true_label = os.path.basename(subdir)
            predicted_label, conf = predict_image(img_path)
            if predicted_label:
                image_count += 1
                y_true.append(true_label)
                y_pred.append(predicted_label)
                print(f"[{image_count}] 🖼️ {file}")
                print(f"   ✅ True: {true_label}")
                print(f"   🔍 Predicted: {predicted_label}")
                print(f"   🎯 Confidence: {conf:.2f}%\n")

# -----------------------------
# Evaluation
# -----------------------------
if y_true and y_pred:
    print("\n📊 Classification Report:\n")
    print(classification_report(y_true, y_pred))
    print("\n📊 Confusion Matrix:\n")
    print(confusion_matrix(y_true, y_pred))
else:
    print("⚠️ No valid images found in the test directory.")
