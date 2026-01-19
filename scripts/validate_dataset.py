import os
from pathlib import Path
from PIL import Image

dataset_path = r"C:\organized_plant_dataset"
valid_extensions = ('.jpg', '.jpeg', '.png')

print(f"Scanning dataset: {dataset_path}")
if not os.path.exists(dataset_path):
    print(f"Error: Dataset path '{dataset_path}' not found.")
    exit(1)

file_count = 0
corrupted_count = 0
for root, _, files in os.walk(dataset_path):
    print(f"Checking directory: {root}")
    for file in files:
        file_count += 1
        if file.lower().endswith(valid_extensions):
            file_path = os.path.join(root, file)
            try:
                img = Image.open(file_path).convert('RGB')
                img.verify()
                img = Image.open(file_path).convert('RGB')
                img.load()
                print(f"Valid image: {file_path}")
            except Exception as e:
                print(f"Corrupted image: {file_path} ({str(e)})")
                os.remove(file_path)
                corrupted_count += 1
        else:
            print(f"Skipping non-image file: {os.path.join(root, file)}")
print(f"Total files processed: {file_count}")
print(f"Corrupted files removed: {corrupted_count}")