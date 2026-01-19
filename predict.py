"""
Use trained model to predict plant diseases
Supports single image or batch prediction

Usage:
  python predict.py --model path/to/model.h5 --image plant.jpg
  python predict.py --model path/to/model.h5 --batch test_images/
"""

import os
import sys
import json
import argparse
import numpy as np
from pathlib import Path
from datetime import datetime
import tensorflow as tf
from tensorflow import keras
from PIL import Image
import matplotlib.pyplot as plt


class PlantDiseasePredictor:
    """Load trained model and make predictions"""
    
    def __init__(self, model_path, metadata_path=None):
        self.model_path = Path(model_path)
        
        # Load model
        print(f"Loading model from {model_path}...")
        self.model = keras.models.load_model(model_path)
        print("Model loaded successfully!")
        
        # Load metadata
        if metadata_path:
            with open(metadata_path, 'r') as f:
                self.metadata = json.load(f)
        else:
            # Try to find metadata file
            metadata_file = str(model_path).replace('.h5', '_metadata.json')
            if os.path.exists(metadata_file):
                with open(metadata_file, 'r') as f:
                    self.metadata = json.load(f)
            else:
                # Default metadata
                self.metadata = {
                    'img_size': 224,
                    'class_names': None
                }
        
        self.img_size = self.metadata.get('img_size', 224)
        self.class_names = self.metadata.get('class_names')
        
        if self.class_names:
            print(f"Classes: {', '.join(self.class_names)}")
        else:
            print("Warning: Class names not found in metadata")
    
    def preprocess_image(self, image_path):
        """Preprocess image for prediction"""
        img = Image.open(image_path)
        img = img.convert('RGB')
        img = img.resize((self.img_size, self.img_size))
        
        # Convert to array and normalize
        img_array = np.array(img) / 255.0
        img_array = np.expand_dims(img_array, axis=0)
        
        return img_array
    
    def predict_single(self, image_path, top_k=3):
        """Predict disease for single image"""
        
        # Preprocess
        img_array = self.preprocess_image(image_path)
        
        # Predict
        predictions = self.model.predict(img_array, verbose=0)[0]
        
        # Get top predictions
        top_indices = np.argsort(predictions)[-top_k:][::-1]
        
        results = []
        for idx in top_indices:
            class_name = self.class_names[idx] if self.class_names else f"Class_{idx}"
            confidence = float(predictions[idx]) * 100
            results.append({
                'class': class_name,
                'confidence': confidence
            })
        
        return results
    
    def predict_batch(self, folder_path):
        """Predict for all images in folder"""
        
        folder = Path(folder_path)
        image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif'}
        
        # Find all images
        images = []
        for ext in image_extensions:
            images.extend(folder.glob(f'**/*{ext}'))
            images.extend(folder.glob(f'**/*{ext.upper()}'))
        
        if not images:
            print(f"No images found in {folder_path}")
            return []
        
        print(f"Found {len(images)} images. Predicting...")
        
        results = []
        for i, img_path in enumerate(images, 1):
            try:
                predictions = self.predict_single(img_path)
                
                result = {
                    'filename': img_path.name,
                    'path': str(img_path),
                    'predictions': predictions,
                    'top_class': predictions[0]['class'],
                    'top_confidence': predictions[0]['confidence']
                }
                results.append(result)
                
                if i % 50 == 0:
                    print(f"Processed {i}/{len(images)} images...")
                    
            except Exception as e:
                print(f"Error processing {img_path.name}: {e}")
        
        return results
    
    def visualize_prediction(self, image_path, save_path=None):
        """Visualize prediction with image"""
        
        predictions = self.predict_single(image_path)
        
        # Load image
        img = Image.open(image_path)
        
        # Create plot
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        
        # Display image
        ax1.imshow(img)
        ax1.axis('off')
        ax1.set_title(f'Input: {Path(image_path).name}', fontsize=12, fontweight='bold')
        
        # Display predictions
        classes = [p['class'] for p in predictions]
        confidences = [p['confidence'] for p in predictions]
        colors = ['green' if confidences[0] > 80 else 'orange' if confidences[0] > 60 else 'red']
        colors.extend(['lightgray'] * (len(classes) - 1))
        
        bars = ax2.barh(classes, confidences, color=colors)
        ax2.set_xlabel('Confidence (%)', fontsize=11)
        ax2.set_title('Predictions', fontsize=12, fontweight='bold')
        ax2.set_xlim(0, 100)
        
        # Add confidence values on bars
        for bar, conf in zip(bars, confidences):
            width = bar.get_width()
            ax2.text(width + 2, bar.get_y() + bar.get_height()/2, 
                    f'{conf:.1f}%', va='center', fontsize=10)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Visualization saved to {save_path}")
        else:
            plt.show()
        
        plt.close()


def main():
    parser = argparse.ArgumentParser(description='Predict plant diseases using trained model')
    parser.add_argument('--model', type=str, required=True, help='Path to trained model (.h5)')
    parser.add_argument('--image', type=str, help='Single image to predict')
    parser.add_argument('--batch', type=str, help='Folder of images for batch prediction')
    parser.add_argument('--visualize', action='store_true', help='Visualize predictions')
    parser.add_argument('--output', type=str, help='Output file for batch results')
    
    args = parser.parse_args()
    
    # Check if model exists
    if not os.path.exists(args.model):
        print(f"Error: Model file not found: {args.model}")
        sys.exit(1)
    
    # Initialize predictor
    predictor = PlantDiseasePredictor(args.model)
    
    # Single image prediction
    if args.image:
        if not os.path.exists(args.image):
            print(f"Error: Image not found: {args.image}")
            sys.exit(1)
        
        print(f"\nPredicting: {args.image}")
        print("="*50)
        
        results = predictor.predict_single(args.image, top_k=3)
        
        print("\nPredictions:")
        for i, pred in enumerate(results, 1):
            print(f"{i}. {pred['class']:25s} {pred['confidence']:6.2f}%")
        
        # Visualize if requested
        if args.visualize:
            save_path = args.image.replace('.jpg', '_prediction.png').replace('.png', '_prediction.png')
            predictor.visualize_prediction(args.image, save_path)
    
    # Batch prediction
    elif args.batch:
        if not os.path.exists(args.batch):
            print(f"Error: Folder not found: {args.batch}")
            sys.exit(1)
        
        print(f"\nBatch prediction: {args.batch}")
        print("="*50)
        
        results = predictor.predict_batch(args.batch)
        
        if results:
            # Summary statistics
            from collections import Counter
            
            top_classes = [r['top_class'] for r in results]
            class_counts = Counter(top_classes)
            
            print(f"\nProcessed {len(results)} images")
            print("\nDisease Distribution:")
            for disease, count in class_counts.most_common():
                percentage = (count / len(results)) * 100
                print(f"  {disease:25s}: {count:4d} ({percentage:5.1f}%)")
            
            # Save results
            if args.output:
                output_path = args.output
            else:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                output_path = f"predictions_{timestamp}.json"
            
            with open(output_path, 'w') as f:
                json.dump(results, f, indent=2)
            
            print(f"\nResults saved to: {output_path}")
            
            # Also save CSV
            csv_path = output_path.replace('.json', '.csv')
            import csv
            with open(csv_path, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=['filename', 'top_class', 'top_confidence'])
                writer.writeheader()
                for result in results:
                    writer.writerow({
                        'filename': result['filename'],
                        'top_class': result['top_class'],
                        'top_confidence': f"{result['top_confidence']:.2f}"
                    })
            print(f"CSV saved to: {csv_path}")
    
    else:
        print("Error: Please specify either --image or --batch")
        sys.exit(1)


if __name__ == "__main__":
    main()