from tensorflow.keras.applications import MobileNetV2

# Create a new MobileNetV2 model (no weights, same structure)
model = MobileNetV2(weights=None, input_shape=(224, 224, 3), classes=10)

# Save model as a valid .h5 file
model.save(r"C:\job\plant_disease_mobilenetv2.h5")
print("✅ Model re-saved successfully at C:\\job\\plant_disease_mobilenetv2.h5")
