from tensorflow.keras.models import load_model

# ✅ Correct path to your trained model
MODEL_PATH = r"C:\job\plant_disease_mobilenetv2.h5"

try:
    # Load the model
    model = load_model(MODEL_PATH)
    print("✅ Model loaded successfully!")
    model.summary()  # Prints model architecture
except Exception as e:
    print(f"❌ Failed to load model: {e}")
