# 🌾 AI FARMING CHATBOT BACKEND - FINAL FULL VERSION
# Features:
# ✅ Plant disease prediction using trained model
# ✅ Multilingual support (10+ Indian languages)
# ✅ Chatbot for fertilizer, water, and weather queries
# ✅ Dynamic disease info with treatment schedule

from flask import Flask, request, jsonify, session
from flask_cors import CORS
import os
import numpy as np
from PIL import Image
import io
import logging
import pickle
from tensorflow import keras
from io import BytesIO

# ------------------------------
# APP INIT (add secret key for session)
# ------------------------------
app = Flask(__name__)
CORS(app)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # Max 16 MB upload
app.secret_key = "some_secret_key"

# ------------------------------
# TEMP USERS STORAGE (for /register demo)
# ------------------------------
registered_users = []
USERS = {"rahul": "password123", "admin": "adminpass"}

# ------------------------------
# REGISTER ROUTE (session based)
# ------------------------------
@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    for user in registered_users:
        if user['email'] == data['email']:
            return jsonify({"success": False, "message": "Email already exists"})
    registered_users.append(data)
    session['user'] = data
    return jsonify({"success": True, "user": data})

# ------------------------------
# CHECK SESSION ROUTE
# ------------------------------
@app.route("/check-session")
def check_session():
    user = session.get("user")
    if user:
        return jsonify({"logged_in": True, "user": user})
    return jsonify({"logged_in": False})

# -------------------------------------------------------------------------
# ✅ TRANSLATION SERVICE (Optional)
# -------------------------------------------------------------------------
try:
    from translation_service import (
        translate_text,
        translate_disease_full_info,
        is_translation_available
    )
except ImportError:
    def translate_text(text, target_lang, source_lang='en'):
        return text
    def translate_disease_full_info(info, language):
        return info
    def is_translation_available():
        return False

# -------------------------------------------------------------------------
# UPLOAD FOLDER & LOGGING
# -------------------------------------------------------------------------
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# -------------------------------------------------------------------------
# ✅ MODEL CONFIGURATION
# -------------------------------------------------------------------------
MODEL_PATH = r"C:\job\plant_disease_mobilenetv2.h5"
LABELS_PATH = r"C:\job\class_labels.pkl"
IMG_SIZE = 224  # MobileNetV2 standard input size

try:
    model = keras.models.load_model(MODEL_PATH)
    logger.info(f"✅ Model loaded successfully from {MODEL_PATH}")
except Exception as e:
    logger.error(f"❌ Error loading model: {str(e)}")
    model = None

# -------------------------------------------------------------------------
# ✅ CLASS LABELS LOADING
# -------------------------------------------------------------------------
CLASS_NAMES = [
    'Apple___Apple_scab', 'Apple___Black_rot', 'Tomato___Late_blight',
    'Tomato___Early_blight', 'Potato___Early_blight', 'Potato___Late_blight',
    'Corn_(maize)___Common_rust_', 'Grape___Black_rot',
    'Pepper,_bell___Bacterial_spot', 'healthy'
]

if os.path.exists(LABELS_PATH):
    try:
        with open(LABELS_PATH, "rb") as f:
            class_indices = pickle.load(f)
        if isinstance(class_indices, dict):
            CLASS_NAMES = list(class_indices.keys())
            logger.info(f"✅ Loaded {len(CLASS_NAMES)} class labels from {LABELS_PATH}")
        elif isinstance(class_indices, list):
            CLASS_NAMES = class_indices
            logger.info(f"✅ Loaded class labels list from {LABELS_PATH}")
        else:
            logger.warning(f"⚠️ Unknown class_labels.pkl format. Using default CLASS_NAMES.")
    except Exception as e:
        logger.warning(f"⚠️ Error reading {LABELS_PATH}: {e}. Using default CLASS_NAMES.")
else:
    logger.warning("⚠️ class_labels.pkl not found. Using default CLASS_NAMES.")

# -------------------------------------------------------------------------
# ✅ DISEASE DATABASE
# -------------------------------------------------------------------------
DISEASE_DATABASE = {
    'healthy': {
        'disease': 'Healthy Plant',
        'severity': 'None',
        'description': 'Your plant looks healthy and free from diseases!',
        'symptoms': ['Uniform green color', 'No spots or lesions', 'Normal growth'],
        'treatment_schedule': [
            {'day': 0, 'action': 'Continue watering and sunlight routine.'},
            {'day': 7, 'action': 'Inspect for insects or spots.'},
            {'day': 14, 'action': 'Add compost or fertilizer if needed.'},
            {'day': 30, 'action': 'Maintain healthy growth practices.'}
        ]
    },
    'Tomato___Late_blight': {
        'disease': 'Tomato Late Blight',
        'severity': 'Critical',
        'description': 'A serious fungal infection that can destroy tomato plants rapidly.',
        'symptoms': ['Dark brown patches on leaves', 'Fruit rot', 'White mold underside of leaves'],
        'treatment_schedule': [
            {'day': 0, 'action': 'Remove infected leaves and destroy them.'},
            {'day': 3, 'action': 'Spray fungicide (Mancozeb or Chlorothalonil).'},
            {'day': 7, 'action': 'Repeat fungicide treatment.'},
            {'day': 14, 'action': 'Monitor and rotate crops next season.'}
        ]
    },
    'Apple___Apple_scab': {
        'disease': 'Apple Scab',
        'severity': 'Moderate',
        'description': 'Fungal disease causing dark lesions on apple leaves and fruits.',
        'symptoms': ['Olive-brown spots on leaves', 'Cracked fruit skin', 'Early leaf drop'],
        'treatment_schedule': [
            {'day': 0, 'action': 'Prune affected leaves and apply fungicide spray.'},
            {'day': 7, 'action': 'Repeat fungicide treatment.'},
            {'day': 14, 'action': 'Monitor regularly during humid periods.'}
        ]
    }
}

# -------------------------------------------------------------------------
# ✅ HELPER FUNCTIONS
# -------------------------------------------------------------------------
def preprocess_image(image):
    try:
        img = image.convert("RGB")
        img = img.resize((IMG_SIZE, IMG_SIZE))
        img_array = np.array(img).astype('float32') / 255.0
        img_array = np.expand_dims(img_array, axis=0)
        return img_array
    except Exception as e:
        logger.error(f"Error preprocessing image: {str(e)}")
        return None

def analyze_disease(image_array):
    try:
        preds = model.predict(image_array)[0]
        index = np.argmax(preds)
        confidence = float(np.max(preds) * 100)
        return CLASS_NAMES[index], confidence
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        return "unknown", 0

def get_disease_info(name):
    for key in DISEASE_DATABASE:
        if key.lower() in name.lower():
            return DISEASE_DATABASE[key]
    if "healthy" in name.lower():
        return DISEASE_DATABASE["healthy"]
    return {
        "disease": name.replace("_", " ").title(),
        "severity": "Unknown",
        "description": f"Detected {name}. Apply organic fungicide and maintain healthy soil.",
        "symptoms": ["Leaf spots", "Wilting", "Discoloration"],
        "treatment_schedule": [
            {"day": 0, "action": "Remove infected leaves"},
            {"day": 3, "action": "Apply neem oil or fungicide"},
            {"day": 7, "action": "Repeat treatment if symptoms persist"}
        ]
    }

# -------------------------------------------------------------------------
# ✅ ROUTES
# -------------------------------------------------------------------------
@app.route('/')
def home():
    return jsonify({
        "app": "AI Farming Chatbot",
        "status": "running",
        "model": "loaded" if model else "demo mode",
        "languages": ["en", "hi", "ta", "te", "kn", "ml", "mr", "bn", "gu", "pa", "or"],
        "version": "5.0"
    })

@app.route('/predict', methods=['POST'])
def predict():
    try:
        language = request.form.get("language", "en")
        if 'file' not in request.files:
            return jsonify({"error": "No file uploaded"}), 400
        file = request.files['file']
        image = Image.open(io.BytesIO(file.read()))
        processed = preprocess_image(image)
        if processed is None:
            return jsonify({"error": "Invalid image"}), 400
        if model:
            disease, confidence = analyze_disease(processed)
        else:
            import random
            disease = random.choice(CLASS_NAMES)
            confidence = round(random.uniform(80, 98), 2)
        info = get_disease_info(disease)
        if language != "en" and is_translation_available():
            info = translate_disease_full_info(info, language)
            disease_name = translate_text(info['disease'], language)
        else:
            disease_name = info['disease']
        return jsonify({
            "success": True,
            "language": language,
            "disease": disease_name,
            "confidence": round(confidence, 2),
            "severity": info["severity"],
            "description": info["description"],
            "symptoms": info["symptoms"],
            "treatment_schedule": info["treatment_schedule"]
        })
    except Exception as e:
        logger.error(f"Prediction Error: {str(e)}")
        return jsonify({"error": f"Prediction failed: {str(e)}"}), 500

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        message = data.get("message", "").lower()
        lang = data.get("language", "en")
        responses = {
            "fertilizer": "Apply NPK 20-20-20 fertilizer every 15 days and water deeply.",
            "water": "Water early morning and avoid waterlogging. 1-2 inches weekly.",
            "weather": "You can check weather forecasts on IMD or your local weather app.",
            "default": "I can help with 🌱 plant diseases, 💧 watering, and 🌾 fertilizer guidance."
        }
        reply = responses["default"]
        for key in responses:
            if key in message:
                reply = responses[key]
                break
        if lang != "en" and is_translation_available():
            reply = translate_text(reply, lang)
        return jsonify({"success": True, "response": reply, "language": lang})
    except Exception as e:
        logger.error(f"Chat error: {str(e)}")
        return jsonify({"error": "Chat processing failed"}), 500

@app.route('/languages', methods=['GET'])
def get_languages():
    langs = [
        {'code': 'en', 'name': 'English'},
        {'code': 'hi', 'name': 'Hindi'},
        {'code': 'ta', 'name': 'Tamil'},
        {'code': 'te', 'name': 'Telugu'},
        {'code': 'kn', 'name': 'Kannada'},
        {'code': 'ml', 'name': 'Malayalam'},
        {'code': 'mr', 'name': 'Marathi'},
        {'code': 'bn', 'name': 'Bengali'},
        {'code': 'gu', 'name': 'Gujarati'},
        {'code': 'pa', 'name': 'Punjabi'},
        {'code': 'or', 'name': 'Odia'}
    ]
    return jsonify({
        "success": True,
        "languages": langs,
        "translation_service": "dynamic" if is_translation_available() else "static"
    })

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        "status": "running",
        "model_loaded": model is not None,
        "translation_available": is_translation_available()
    })

# ✅ USERS LOGIN DATA

@app.route('/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        email = data.get("email")
        password = data.get("password")
        if not email or not password:
            return jsonify({"success": False, "message": "Email and password required"}), 400

        # Check in registered_users
        user = next((u for u in registered_users if u['email'] == email and u['password'] == password), None)

        # If not found, check in static USERS dict
        if not user and email in USERS and USERS[email] == password:
            user = {"email": email}

        if user:
            session['user'] = user
            return jsonify({"success": True, "user": user, "message": "Login successful"})
        else:
            return jsonify({"success": False, "message": "Invalid email or password"}), 401
    except Exception as e:
        logger.error(f"Login error: {str(e)}")
        return jsonify({"success": False, "message": "Login failed"}), 500


# -------------------------------------------------------------------------
# ✅ RUN APP
# -------------------------------------------------------------------------
if __name__ == "__main__":
    print("\n🌾 AI FARMING CHATBOT - Backend Running")
    print(f"✅ Model: {'Loaded' if model else 'Demo Mode'}")
    print(f"🌐 API URL: http://127.0.0.1:5000\n")
    app.run(host="0.0.0.0", port=5000, debug=True)
