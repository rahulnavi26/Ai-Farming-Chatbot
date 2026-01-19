# Complete Plant Disease Detection Training Guide

## 🎯 What You Need

### 1. Hardware Requirements
- **Minimum**: 8GB RAM, CPU (slow but works)
- **Recommended**: 16GB RAM, NVIDIA GPU with 6GB+ VRAM
- **Optimal**: 32GB RAM, NVIDIA GPU with 8GB+ VRAM

### 2. Software Requirements
- Python 3.8 - 3.11 (TensorFlow doesn't fully support 3.12 yet)
- 10GB free disk space

### 3. Dataset Requirements
- **Minimum**: 100 images per disease class
- **Recommended**: 500-1000 images per class
- **Optimal**: 2000+ images per class
- Images should be labeled/organized by disease type

---

## 📁 Step 1: Organize Your Dataset

You mentioned all images are in one folder. You need to organize them into subfolders by disease class.

### Option A: Automatic Organization (if filenames contain disease names)

```bash
python organize_dataset.py --source your_images_folder --output dataset --mode auto
```

### Option B: Interactive Organization (you choose for each image)

```bash
python organize_dataset.py --source your_images_folder --output dataset --mode interactive
```

### Option C: Manual Organization (create folders, you move files)

```bash
python organize_dataset.py --source your_images_folder --output dataset --mode structure
```

### Expected Final Structure:

```
dataset/
├── Apple_scab/
│   ├── image1.jpg
│   ├── image2.jpg
│   └── ... (100+ images)
├── Apple_black_rot/
│   └── ... (100+ images)
├── Corn_rust/
│   └── ... (100+ images)
├── Grape_black_rot/
│   └── ... (100+ images)
├── Potato_late_blight/
│   └── ... (100+ images)
├── Tomato_late_blight/
│   └── ... (100+ images)
├── Bacterial_blight/
│   └── ... (100+ images)
├── Powdery_mildew/
│   └── ... (100+ images)
└── Healthy/
    └── ... (100+ images)
```

---

## 🔧 Step 2: Install Dependencies

```bash
# Install all required packages
pip install -r requirements_training.txt

# Verify installation
python -c "import tensorflow as tf; print(f'TensorFlow: {tf.__version__}'); print(f'GPU Available: {tf.config.list_physical_devices(\"GPU\")}')"
```

### If you have NVIDIA GPU (for faster training):

```bash
# Install CUDA Toolkit and cuDNN first from NVIDIA website
# Then install GPU-enabled TensorFlow
pip install tensorflow-gpu>=2.13.0
```

---

## 🚀 Step 3: Train Your Model

### Basic Training (MobileNetV2 - Fast & Efficient):

```bash
python train_model.py --data_dir dataset --epochs 50 --batch_size 32
```

### Advanced Training Options:

```bash
# Use EfficientNet (Better accuracy, slower)
python train_model.py --data_dir dataset --model efficientnet --epochs 50

# Use ResNet50 (Highest accuracy, slowest)
python train_model.py --data_dir dataset --model resnet50 --epochs 75

# Custom settings
python train_model.py \
    --data_dir dataset \
    --model mobilenetv2 \
    --img_size 224 \
    --batch_size 32 \
    --epochs 50 \
    --initial_epochs 20 \
    --lr 0.0001
```

### Training Parameters Explained:

- `--data_dir`: Path to organized dataset folder
- `--model`: Architecture (mobilenetv2, efficientnet, resnet50)
- `--img_size`: Image size (224 is standard, can use 299 for better accuracy)
- `--batch_size`: Images per training step (32 for 8GB RAM, 64 for 16GB+)
- `--epochs`: Total training cycles (50-100 typical)
- `--initial_epochs`: Epochs with frozen base (20-30 typical)
- `--lr`: Learning rate (0.0001 is standard)

---

## ⏱️ Training Time Estimates

| Hardware | Images | Model | Time |
|----------|--------|-------|------|
| CPU | 1000 | MobileNetV2 | 3-5 hours |
| CPU | 5000 | MobileNetV2 | 12-20 hours |
| GPU (GTX 1660) | 1000 | MobileNetV2 | 15-30 min |
| GPU (GTX 1660) | 5000 | MobileNetV2 | 1-2 hours |
| GPU (RTX 3070) | 5000 | EfficientNet | 30-60 min |
| GPU (RTX 3070) | 10000 | ResNet50 | 2-4 hours |

---

## 📊 Step 4: Monitor Training

During training, you'll see:

```
Epoch 1/50
32/32 [==============================] - 45s 1s/step
loss: 2.1543 - accuracy: 0.3125 - val_loss: 1.8765 - val_accuracy: 0.4500

Epoch 10/50
32/32 [==============================] - 42s 1s/step
loss: 0.8234 - accuracy: 0.7250 - val_loss: 0.6543 - val_accuracy: 0.7800

Epoch 50/50
32/32 [==============================] - 41s 1s/step
loss: 0.1234 - accuracy: 0.9625 - val_loss: 0.3456 - val_accuracy: 0.8950
```

### What to Look For:

✅ **Good Training**:
- Validation accuracy increases steadily
- Gap between train/val accuracy < 10%
- Final validation accuracy > 85%

⚠️ **Overfitting** (model memorizes training data):
- Train accuracy >> Val accuracy (gap > 15%)
- Val accuracy plateaus or decreases
- **Solution**: Reduce epochs, increase data augmentation

⚠️ **Underfitting** (model doesn't learn enough):
- Both accuracies are low (< 70%)
- **Solution**: Train longer, use bigger model, check data quality

---

## 📈 Step 5: View Results

After training, check the `training_outputs/` folder:

```
training_outputs/
├── models/
│   ├── best_model_20241004_143022.h5        # Trained model
│   ├── best_model_20241004_143022_metadata.json
│   └── best_model_20241004_143022_savedmodel/
├── plots/
│   ├── training_history.png                 # Accuracy/loss curves
│   └── confusion_matrix.png                 # Per-class performance
```

### Understanding the Confusion Matrix:

```
                Predicted
              Apple  Corn  Grape  ...
Actual Apple  [95]    2     1
       Corn     3   [92]    3
       Grape    1     2   [94]
```

Numbers in brackets show correct predictions (diagonal).
Off-diagonal numbers show misclassifications.

---

## 🎯 Step 6: Use Your Trained Model

### Single Image Prediction:

```bash
python predict.py --model training_outputs/models/best_model_20241004_143022.h5 --image test.jpg --visualize
```

Output:
```
Predictions:
1. Potato_late_blight      87.34%
2. Tomato_late_blight      8.12%
3. Healthy                 2.45%
```

### Batch Prediction:

```bash
python predict.py --model training_outputs/models/best_model_20241004_143022.h5 --batch test_images/
```

Output:
```
Processed 156 images

Disease Distribution:
  Healthy                  : 42 (26.9%)
  Potato_late_blight      : 28 (17.9%)
  Apple_scab              : 24 (15.4%)
  ...

Results saved to: predictions_20241004_143530.json
CSV saved to: predictions_20241004_143530.csv
```

---

## 🔄 Step 7: Integrate with Your Flask App

Update your `app.py` to use the trained model:

```python
# At the top of app.py, replace the simulation with:
import tensorflow as tf
from tensorflow import keras

# Load trained model
MODEL_PATH = 'training_outputs/models/best_model_20241004_143022.h5'
model = keras.models.load_model(MODEL_PATH)

# Update analyze_plant_disease function:
def analyze_plant_disease(image_array):
    """Use real trained model for prediction"""
    try:
        # Prepare image
        img_array = np.expand_dims(image_array, axis=0)
        
        # Predict
        predictions = model.predict(img_array, verbose=0)[0]
        
        # Get top prediction
        predicted_class_idx = np.argmax(predictions)
        confidence = float(predictions[predicted_class_idx]) * 100
        
        # Map index to disease name
        class_names = list(DISEASE_DATABASE.keys())
        predicted_disease = class_names[predicted_class_idx]
        
        return predicted_disease, int(confidence)
        
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        return 'Healthy', 75
```

---

## 📚 Model Architecture Comparison

| Model | Size | Speed | Accuracy | Best For |
|-------|------|-------|----------|----------|
| **MobileNetV2** | 14MB | Fast | 85-90% | Mobile apps, fast inference |
| **EfficientNetB0** | 29MB | Medium | 88-93% | Balance of speed & accuracy |
| **ResNet50** | 98MB | Slow | 90-95% | Maximum accuracy, desktop apps |

---

## 🎓 Training Best Practices

### 1. Data Quality > Quantity
- 500 good quality images > 2000 poor quality images
- Remove blurry, mislabeled, or irrelevant images
- Ensure diverse lighting, angles, backgrounds

### 2. Class Balance
- Try to have similar number of images per class
- If imbalanced, use class weights or oversample minority classes

### 3. Data Augmentation
- The training script automatically applies:
  - Rotation, flipping, zooming
  - Brightness/contrast changes
  - Prevents overfitting

### 4. Transfer Learning
- We use pre-trained models (ImageNet weights)
- Much faster than training from scratch
- Requires less data

### 5. Two-Phase Training
- **Phase 1**: Train only classification head (fast)
- **Phase 2**: Fine-tune entire network (slow, better accuracy)

---

## 🐛 Troubleshooting

### "Out of Memory" Error:
```bash
# Reduce batch size
python train_model.py --data_dir dataset --batch_size 16

# Or use smaller images
python train_model.py --data_dir dataset --img_size 128
```

### "No images found" Error:
- Check dataset folder structure
- Verify image file extensions (.jpg, .png supported)
- Make sure subfolders are named correctly

### "Val accuracy not improving":
- Train for more epochs
- Check if dataset has enough variety
- Try different learning rate: `--lr 0.00001`

### "Model predicts everything as one class":
- Dataset is imbalanced - balance your classes
- Learning rate too high - reduce it
- Not enough training - increase epochs

---

## 🎯 Expected Results

### Minimum Viable Model:
- 100 images per class
- 30 epochs
- MobileNetV2
- **Expected accuracy**: 75-80%

### Good Production Model:
- 500 images per class
- 50 epochs
- EfficientNetB0
- **Expected accuracy**: 85-90%

### Excellent Model:
- 2000+ images per class
- 75 epochs
- ResNet50 or EfficientNet
- **Expected accuracy**: 90-95%

---

## 📝 Quick Start Summary

```bash
# 1. Install dependencies
pip install -r requirements_training.txt

# 2. Organize dataset
python organize_dataset.py --source my_images --output dataset --mode auto

# 3. Train model
python train_model.py --data_dir dataset --epochs 50

# 4. Test model
python predict.py --model training_outputs/models/best_model_*.h5 --image test.jpg --visualize

# 5. Use in production
# Update app.py to load the trained model
python app.py
```

---

## 🚀 Next Steps

1. **Collect more data** - More diverse images = better accuracy
2. **Try different architectures** - Test MobileNet vs EfficientNet vs ResNet
3. **Hyperparameter tuning** - Experiment with learning rates, batch sizes
4. **Deploy model** - Integrate with your Flask app
5. **Continuous improvement** - Retrain with new data periodically

Good luck with your training! 🌱