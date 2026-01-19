"""
Organize ALL plant disease images from your dataset into a clean training structure.
Updated to match YOUR actual folder names.
"""

import os
import shutil

# ============================
# SETTINGS - UPDATE FOLDER PATHS
# ============================

# Path to your messy dataset
SOURCE = r"C:\plant disease dataset"

# Path where the organized dataset will be created
OUTPUT = r"C:\organized_plant_dataset"

# ============================
# FUNCTION TO COPY IMAGES
# ============================

def copy_images_from_folder(source_folder, dest_folder):
    """Copy all images from source to destination folder."""
    os.makedirs(dest_folder, exist_ok=True)
    
    valid_ext = {'.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG'}
    count = 0
    
    for root, dirs, files in os.walk(source_folder):
        for file in files:
            if os.path.splitext(file)[1] in valid_ext:
                src = os.path.join(root, file)
                dst = os.path.join(dest_folder, f"{count:05d}_{file}")
                try:
                    shutil.copy2(src, dst)
                    count += 1
                except Exception:
                    pass  # Skip errors silently
    
    return count

# ============================
# MAIN ORGANIZATION SCRIPT
# ============================

def main():
    print("Organizing your plant disease dataset...")
    print(f"Source: {SOURCE}")
    print(f"Output: {OUTPUT}\n")
    
    # Get all folders in source
    all_folders = {}
    for item in os.listdir(SOURCE):
        path = os.path.join(SOURCE, item)
        if os.path.isdir(path):
            all_folders[item] = path
    
    print(f"Found {len(all_folders)} folders\n")
    
    # Map disease names to possible source folders
    disease_map = {
        'Apple_Scab': ['Apple__scab', 'Apple_scab'],
        'Apple_Black_Rot': ['Apple__black_rot', 'Apple_black_rot', 'Black Rot', 'BlackRot'],
        'Apple_Cedar_Rust': ['Apple__rust', 'Apple_cedar_rust'],
        'Apple_Healthy': ['Apple__healthy'],
        'Corn_Common_Rust': ['Corn__common_rust'],
        'Corn_Gray_Leaf_Spot': ['Corn__gray_leaf_spot'],
        'Corn_Northern_Blight': ['Corn__northern_leaf_blight'],
        'Corn_Healthy': ['Corn__healthy'],
        'Cassava_Bacterial_Blight': ['Cassava__bacterial_blight'],
        'Cassava_Brown_Streak': ['Cassava__brown_streak_disease'],
        'Cassava_Mosaic': ['Cassava__mosaic_disease'],
        'Cassava_Healthy': ['Cassava__healthy'],
        'Cherry_Powdery_Mildew': ['Cherry__powdery_mildew'],
        'Cherry_Healthy': ['Cherry__healthy'],
        'Chili_Leaf_Curl': ['Chili__leaf curl'],
        'Chili_Leaf_Spot': ['Chili__leaf spot'],
        'Chili_Whitefly': ['Chili__whitefly'],
        'Chili_Healthy': ['Chili__healthy'],
        'Coffee_Cercospora_Leaf_Spot': ['Coffee__cercospora_leaf_spot'],
        'Coffee_Rust': ['Coffee__rust'],
        'Coffee_Red_Spider_Mite': ['Coffee__red_spider_mite'],
        'Coffee_Healthy': ['Coffee__healthy'],
        'Cucumber_Diseased': ['Cucumber__diseased'],
        'Cucumber_Healthy': ['Cucumber__healthy'],
        'Cotton_Diseased': ['Cotton leaves', 'Cotton plant disease'],
        'Banana_LSD': ['BananaLSD'],
        'Black_Pepper': ['BLACK_PEPPER_DATASET'],
        'Brinjal': ['Brinjal'],
        'Bell_Pepper': ['Bell Pepper'],
        'Grape_Black_Measles': ['Black Measles', 'BlackMeasles'],
    }
    
    # Process each disease class
    total_classes = 0
    total_images = 0
    successful = []
    
    for disease_name, possible_folders in disease_map.items():
        found_images = 0
        dest_folder = os.path.join(OUTPUT, disease_name)
        
        for folder_identifier in possible_folders:
            # Full path or folder name
            if os.path.exists(folder_identifier):
                source_path = folder_identifier
                count = copy_images_from_folder(source_path, dest_folder)
                found_images += count
            elif folder_identifier in all_folders:
                source_path = all_folders[folder_identifier]
                count = copy_images_from_folder(source_path, dest_folder)
                found_images += count
        
        if found_images >= 30:  # minimum images threshold
            print(f"✓ {disease_name:40s}: {found_images:5d} images")
            total_classes += 1
            total_images += found_images
            successful.append((disease_name, found_images))
        else:
            if found_images > 0:
                print(f"✗ {disease_name:40s}: {found_images:5d} images (too few)")
                if os.path.exists(dest_folder):
                    shutil.rmtree(dest_folder)
    
    print("\n" + "="*70)
    print(f"COMPLETE!")
    print(f"Total disease classes: {total_classes}")
    print(f"Total images: {total_images:,}")
    print(f"\nDataset created at: {OUTPUT}")
    
    if total_classes > 0:
        print("\nSUCCESSFUL CLASSES:")
        for name, count in successful[:10]:
            print(f"  {name}: {count} images")
        if len(successful) > 10:
            print(f"  ... and {len(successful)-10} more")
        
        print("\nTO TRAIN, RUN:")
        print(f'python train_model.py --dataset_path "{OUTPUT}" --epochs 100 --batch_size 8')
    else:
        print("\nNO CLASSES FOUND - Check folder names!")

# ============================
# RUN SCRIPT
# ============================

if __name__ == "__main__":
    main()
