import pickle

class_indices = {
    'Apple___Apple_scab': 0,
    'Apple___Black_rot': 1,
    'Tomato___Late_blight': 2,
    'Tomato___Early_blight': 3,
    'Potato___Early_blight': 4,
    'Potato___Late_blight': 5,
    'Corn_(maize)___Common_rust_': 6,
    'Grape___Black_rot': 7,
    'Pepper,_bell___Bacterial_spot': 8,
    'healthy': 9
}

with open(r"C:\job\class_labels.pkl", "wb") as f:
    pickle.dump(class_indices, f)

print("✅ Fixed class_labels.pkl created successfully!")
