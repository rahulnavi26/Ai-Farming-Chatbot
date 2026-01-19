import os
import shutil
import random

train_dir = r"C:\organized_plant_dataset\train"
val_dir = r"C:\organized_plant_dataset\validation"
val_split = 0.1  # 10% for validation

# Ensure validation folder exists
os.makedirs(val_dir, exist_ok=True)

for class_name in os.listdir(train_dir):
    train_class_path = os.path.join(train_dir, class_name)
    val_class_path = os.path.join(val_dir, class_name)
    os.makedirs(val_class_path, exist_ok=True)

    # Collect all images recursively
    images = []
    for root, _, files in os.walk(train_class_path):
        for f in files:
            if f.lower().endswith(('.jpg', '.jpeg', '.png')):
                images.append(os.path.join(root, f))

    val_count = max(1, int(len(images) * val_split))  # ensure at least 1 image
    val_images = random.sample(images, val_count)

    for img_path in val_images:
        shutil.move(img_path, os.path.join(val_class_path, os.path.basename(img_path)))

    print(f"✅ Moved {len(val_images)} images from {class_name} to validation")

print("✅ Train-validation split complete!")
