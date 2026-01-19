# batch_analyze.py
# Enhanced batch processing that works with your existing Flask app
# Usage: python batch_analyze.py test_images

import os
import json
import glob
import time
from datetime import datetime
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed

# Import your existing disease detection logic from app.py
try:
    from app import preprocess_image, analyze_plant_disease, DISEASE_DATABASE
    print("Using existing disease detection from app.py")
except ImportError:
    print("Error: Could not import from app.py. Make sure app.py is in the same folder.")
    exit(1)

def find_all_images(folder_path):
    """Find all image files in folder and subfolders"""
    image_extensions = ['*.jpg', '*.jpeg', '*.png', '*.gif', '*.bmp', '*.tiff', '*.webp']
    image_files = []
    
    for ext in image_extensions:
        # Search in main folder and all subfolders
        pattern = os.path.join(folder_path, '**', ext)
        image_files.extend(glob.glob(pattern, recursive=True))
        # Also search for uppercase extensions
        pattern = os.path.join(folder_path, '**', ext.upper())
        image_files.extend(glob.glob(pattern, recursive=True))
    
    return image_files

def analyze_single_image_enhanced(image_path):
    """Analyze single image using your existing app.py functions"""
    try:
        from PIL import Image
        import numpy as np
        
        # Load and preprocess image (using your existing function)
        image = Image.open(image_path)
        processed_image = preprocess_image(image)
        
        if processed_image is None:
            return None
        
        # Analyze disease (using your existing function) 
        predicted_disease, confidence = analyze_plant_disease(processed_image)
        
        # Get disease info from your existing database
        disease_info = DISEASE_DATABASE.get(predicted_disease, DISEASE_DATABASE['Healthy'])
        
        # Enhanced result with more details
        result = {
            'filename': os.path.basename(image_path),
            'full_path': image_path,
            'folder': os.path.dirname(image_path).split(os.sep)[-1],
            'predicted_disease': predicted_disease,
            'disease_name': disease_info['disease'],
            'confidence': confidence,
            'description': disease_info['description'],
            'symptoms': disease_info['symptoms'],
            'treatments': disease_info['treatments'],
            'severity': get_severity_level(confidence, predicted_disease),
            'analysis_timestamp': datetime.now().isoformat(),
            'file_size_mb': os.path.getsize(image_path) / (1024 * 1024),
            'image_dimensions': f"{image.size[0]}x{image.size[1]}"
        }
        
        return result
        
    except Exception as e:
        print(f"Error analyzing {image_path}: {e}")
        return None

def get_severity_level(confidence, disease):
    """Get severity level based on disease and confidence"""
    if disease == 'Healthy':
        return 'None'
    
    critical_diseases = ['Potato___Late_blight', 'Tomato___Late_blight']
    high_diseases = ['Apple___Black_rot', 'Grape___Black_rot', 'Bacterial_Blight']
    
    if disease in critical_diseases and confidence > 80:
        return 'Critical'
    elif disease in high_diseases and confidence > 75:
        return 'High'
    elif confidence > 70:
        return 'Moderate'
    else:
        return 'Low'

def process_batch_images(image_folder, max_workers=4):
    """Process all images in folder using parallel processing"""
    
    # Find all images
    image_files = find_all_images(image_folder)
    
    if not image_files:
        print(f"No image files found in {image_folder}")
        return []
    
    print(f"Found {len(image_files)} images to analyze...")
    print(f"Using {max_workers} parallel workers")
    print("-" * 50)
    
    results = []
    failed_count = 0
    start_time = time.time()
    
    # Process images in parallel
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Submit all tasks
        future_to_image = {
            executor.submit(analyze_single_image_enhanced, img_path): img_path 
            for img_path in image_files
        }
        
        # Process completed tasks
        for i, future in enumerate(as_completed(future_to_image)):
            image_path = future_to_image[future]
            
            try:
                result = future.result()
                if result:
                    results.append(result)
                else:
                    failed_count += 1
                    
            except Exception as e:
                print(f"Failed to process {os.path.basename(image_path)}: {e}")
                failed_count += 1
            
            # Progress update every 25 images
            if (i + 1) % 25 == 0:
                elapsed = time.time() - start_time
                rate = (i + 1) / elapsed
                remaining = (len(image_files) - i - 1) / rate
                print(f"Processed: {i + 1}/{len(image_files)} images | "
                      f"Rate: {rate:.1f} img/sec | "
                      f"ETA: {remaining/60:.1f} min")
    
    total_time = time.time() - start_time
    print(f"\nBatch processing complete!")
    print(f"Total time: {total_time:.1f} seconds")
    print(f"Successful: {len(results)} | Failed: {failed_count}")
    
    return results

def generate_summary_report(results):
    """Generate text summary of results"""
    if not results:
        return "No results to summarize"
    
    # Calculate statistics
    total_images = len(results)
    disease_counts = Counter([r['disease_name'] for r in results])
    severity_counts = Counter([r['severity'] for r in results])
    folder_counts = Counter([r['folder'] for r in results])
    avg_confidence = sum([r['confidence'] for r in results]) / total_images
    
    # Generate report
    report = []
    report.append("PLANT DISEASE ANALYSIS SUMMARY")
    report.append("=" * 50)
    report.append(f"Total Images Analyzed: {total_images}")
    report.append(f"Average Confidence: {avg_confidence:.1f}%")
    report.append(f"Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append("")
    
    report.append("DISEASES DETECTED:")
    for disease, count in disease_counts.most_common():
        percentage = (count / total_images) * 100
        report.append(f"  {disease}: {count} images ({percentage:.1f}%)")
    report.append("")
    
    report.append("SEVERITY LEVELS:")
    for severity, count in severity_counts.most_common():
        percentage = (count / total_images) * 100
        report.append(f"  {severity}: {count} images ({percentage:.1f}%)")
    report.append("")
    
    report.append("FOLDER BREAKDOWN:")
    for folder, count in folder_counts.most_common():
        percentage = (count / total_images) * 100
        report.append(f"  {folder}/: {count} images ({percentage:.1f}%)")
    report.append("")
    
    # Critical cases
    critical_cases = [r for r in results if r['severity'] in ['Critical', 'High']]
    if critical_cases:
        report.append(f"URGENT ATTENTION NEEDED ({len(critical_cases)} images):")
        for case in critical_cases:
            report.append(f"  {case['filename']}: {case['disease_name']} ({case['severity']})")
    
    return "\n".join(report)

def save_results(results, output_prefix="batch_analysis"):
    """Save results in multiple formats"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # 1. Save complete JSON results
    json_file = f"{output_prefix}_{timestamp}.json"
    with open(json_file, 'w') as f:
        json.dump(results, f, indent=2)
    print(f"Complete results saved: {json_file}")
    
    # 2. Save CSV summary
    csv_file = f"{output_prefix}_summary_{timestamp}.csv"
    import csv
    with open(csv_file, 'w', newline='') as f:
        if results:
            fieldnames = ['filename', 'folder', 'disease_name', 'confidence', 'severity', 'file_size_mb']
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for result in results:
                writer.writerow({
                    'filename': result['filename'],
                    'folder': result['folder'],
                    'disease_name': result['disease_name'],
                    'confidence': result['confidence'],
                    'severity': result['severity'],
                    'file_size_mb': round(result['file_size_mb'], 2)
                })
    print(f"CSV summary saved: {csv_file}")
    
    # 3. Save text report
    txt_file = f"{output_prefix}_report_{timestamp}.txt"
    with open(txt_file, 'w') as f:
        f.write(generate_summary_report(results))
    print(f"Text report saved: {txt_file}")
    
    # 4. Generate disease-specific solution files
    solutions_folder = f"solutions_{timestamp}"
    os.makedirs(solutions_folder, exist_ok=True)
    
    diseases_found = set([r['predicted_disease'] for r in results])
    for disease_key in diseases_found:
        disease_info = DISEASE_DATABASE[disease_key]
        affected_images = [r for r in results if r['predicted_disease'] == disease_key]
        
        solution_file = os.path.join(solutions_folder, f"{disease_key.lower().replace('___', '_')}_solution.txt")
        with open(solution_file, 'w') as f:
            f.write(f"DISEASE: {disease_info['disease']}\n")
            f.write(f"AFFECTED IMAGES: {len(affected_images)}\n")
            f.write("=" * 40 + "\n\n")
            
            f.write("DESCRIPTION:\n")
            f.write(f"{disease_info['description']}\n\n")
            
            f.write("SYMPTOMS:\n")
            for i, symptom in enumerate(disease_info['symptoms'], 1):
                f.write(f"{i}. {symptom}\n")
            f.write("\n")
            
            f.write("TREATMENT SOLUTIONS:\n")
            for i, treatment in enumerate(disease_info['treatments'], 1):
                f.write(f"{i}. {treatment}\n")
            f.write("\n")
            
            f.write("AFFECTED IMAGE FILES:\n")
            for img in affected_images:
                f.write(f"- {img['filename']} (Confidence: {img['confidence']}%)\n")
    
    print(f"Disease solution files saved in: {solutions_folder}/")
    
    return json_file, csv_file, txt_file, solutions_folder

def main():
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python batch_analyze.py <image_folder> [workers]")
        print("Example: python batch_analyze.py test_images 8")
        return
    
    image_folder = sys.argv[1]
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    
    if not os.path.exists(image_folder):
        print(f"Error: Folder '{image_folder}' not found")
        return
    
    print("Enhanced Plant Disease Analysis")
    print("=" * 40)
    print(f"Image folder: {image_folder}")
    print(f"Workers: {workers}")
    print(f"Start time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Process all images
    results = process_batch_images(image_folder, workers)
    
    if results:
        # Save results in multiple formats
        json_file, csv_file, txt_file, solutions_folder = save_results(results)
        
        # Print final summary
        print("\n" + "=" * 60)
        print("ANALYSIS COMPLETE")
        print("=" * 60)
        print(f"Images processed: {len(results)}")
        avg_conf = sum([r['confidence'] for r in results]) / len(results)
        print(f"Average confidence: {avg_conf:.1f}%")
        
        disease_counts = Counter([r['disease_name'] for r in results])
        print("\nTop diseases found:")
        for disease, count in disease_counts.most_common(5):
            print(f"  {disease}: {count} images")
        
        print(f"\nOutput files:")
        print(f"  Complete data: {json_file}")
        print(f"  Spreadsheet: {csv_file}")
        print(f"  Summary: {txt_file}")
        print(f"  Solutions: {solutions_folder}/")
    else:
        print("No results generated. Check your image folder and file formats.")

if __name__ == "__main__":
    main()