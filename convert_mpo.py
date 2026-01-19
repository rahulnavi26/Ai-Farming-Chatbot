import imageio
import os
from pathlib import Path

dataset_path = r"C:\organized_plant_dataset"
for root, _, files in os.walk(dataset_path):
    for file in files:
        if file.lower().endswith('.mpo'):
            file_path = os.path.join(root, file)
            try:
                img = imageio.imread(file_path)
                new_path = file_path.replace('.mpo', '.jpg')
                imageio.imwrite(new_path, img)
                os.remove(file_path)
                print(f"Converted {file_path} to {new_path}")
            except Exception as e:
                print(f"Failed to convert {file_path}: {e}")
                os.remove(file_path)    