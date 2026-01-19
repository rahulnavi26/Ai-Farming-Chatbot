# translation_service.py - Advanced NLP Translation Service for Indian Languages
# COMPLETE FIXED VERSION with all required functions

import logging
from functools import lru_cache

# Setup logging
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

# Try to import Google Translate
try:
    from googletrans import Translator
    GOOGLE_TRANSLATE_AVAILABLE = True
    logger.info("Google Translate API loaded successfully")
except ImportError:
    GOOGLE_TRANSLATE_AVAILABLE = False
    logger.warning("Google Translate not available - install with: pip install googletrans==4.0.0-rc1")


# Supported languages configuration
SUPPORTED_LANGUAGES = {
    'en': {'name': 'English', 'native': 'English', 'code': 'en'},
    'hi': {'name': 'Hindi', 'native': 'हिंदी', 'code': 'hi'},
    'ta': {'name': 'Tamil', 'native': 'தமிழ்', 'code': 'ta'},
    'te': {'name': 'Telugu', 'native': 'తెలుగు', 'code': 'te'},
    'kn': {'name': 'Kannada', 'native': 'ಕನ್ನಡ', 'code': 'kn'},
    'ml': {'name': 'Malayalam', 'native': 'മലയാളം', 'code': 'ml'},
    'mr': {'name': 'Marathi', 'native': 'मराठी', 'code': 'mr'},
    'bn': {'name': 'Bengali', 'native': 'বাংলা', 'code': 'bn'},
    'gu': {'name': 'Gujarati', 'native': 'ગુજરાતી', 'code': 'gu'},
    'pa': {'name': 'Punjabi', 'native': 'ਪੰਜਾਬੀ', 'code': 'pa'},
    'or': {'name': 'Odia', 'native': 'ଓଡ଼ିଆ', 'code': 'or'}
}


def get_supported_languages():
    """Return list of supported languages"""
    return SUPPORTED_LANGUAGES


# Static disease name translations (pre-defined for accuracy)
DISEASE_TRANSLATIONS = {
    'Tomato___Late_blight': {
        'hi': 'टमाटर का देर से झुलसा रोग',
        'ta': 'தக்காளி பிற்கால வாட்டம்',
        'te': 'టమాటా ఆలస్య దహనం',
        'kn': 'ಟೊಮೇಟೊ ತಡವಾದ ಬ್ಲೈಟ್',
        'ml': 'തക്കാളി വൈകിയ വാട്ടം',
        'mr': 'टोमॅटो उशीरा झुलस रोग',
        'bn': 'টমেটো দেরী ব্লাইট',
        'gu': 'ટમેટા લેટ બ્લાઈટ',
        'pa': 'ਟਮਾਟਰ ਲੇਟ ਬਲਾਈਟ',
        'or': 'ଟମାଟୋ ବିଳମ୍ବ ଦହନ'
    },
    'Tomato___Early_blight': {
        'hi': 'टमाटर का जल्दी झुलसा रोग',
        'ta': 'தக்காளி ஆரம்ப வாட்டம்',
        'te': 'టమాటా ప్రారంభ దహనం',
        'kn': 'ಟೊಮೇಟೊ ಆರಂಭಿಕ ಬ್ಲೈಟ್',
        'ml': 'തക്കാളി ആദ്യകാല വാട്ടം',
        'mr': 'टोमॅटो लवकर झुलस',
        'bn': 'টমেটো আর্লি ব্লাইট',
        'gu': 'ટમેટા અર્લી બ્લાઈટ',
        'pa': 'ਟਮਾਟਰ ਅਰਲੀ ਬਲਾਈਟ',
        'or': 'ଟମାଟୋ ପ୍ରାରମ୍ଭିକ ଦହନ'
    },
    'Potato___Late_blight': {
        'hi': 'आलू का देर से झुलसा रोग',
        'ta': 'உருளைக்கிழங்கு பிற்கால வாட்டம்',
        'te': 'బంగాళాదుంప ఆలస్య దహనం',
        'kn': 'ಆಲೂಗೆಡ್ಡೆ ತಡವಾದ ಬ್ಲೈಟ್',
        'ml': 'ഉരുളക്കിഴങ്ങ് വൈകിയ വാട്ടം',
        'mr': 'बटाटा उशीरा झुलस',
        'bn': 'আলু দেরী ব্লাইট',
        'gu': 'બટાકા લેટ બ્લાઈટ',
        'pa': 'ਆਲੂ ਲੇਟ ਬਲਾਈਟ',
        'or': 'ଆଳୁ ବିଳମ୍ବ ଦହନ'
    },
    'Potato___Early_blight': {
        'hi': 'आलू का जल्दी झुलसा रोग',
        'ta': 'உருளைக்கிழங்கு ஆரம்ப வாட்டம்',
        'te': 'బంగాళాదుంప ప్రారంభ దహనం',
        'kn': 'ಆಲೂಗೆಡ್ಡೆ ಆರಂಭಿಕ ಬ್ಲೈಟ್',
        'ml': 'ഉരുളക്കിഴങ്ങ് ആദ്യകാല വാട്ടം',
        'mr': 'बटाटा लवकर झुलस',
        'bn': 'আলু আর্লি ব্লাইট',
        'gu': 'બટાકા અર્લી બ્લાઈટ',
        'pa': 'ਆਲੂ ਅਰਲੀ ਬਲਾਈਟ',
        'or': 'ଆଳୁ ପ୍ରାରମ୍ଭିକ ଦହନ'
    },
    'Corn___Common_rust': {
        'hi': 'मक्का का सामान्य रस्ट रोग',
        'ta': 'சோளம் பொதுவான துரு',
        'te': 'మొక్కజొన్న సాధారణ తుప్పు',
        'kn': 'ಮೆಕ್ಕೆ ಸಾಮಾನ್ಯ ತುಕ್ಕು',
        'ml': 'ധാന്യം സാധാരണ തുരുമ്പ്',
        'mr': 'मक्का सामान्य गंज',
        'bn': 'ভুট্টা সাধারণ মরিচা',
        'gu': 'મકાઈ સામાન્ય રસ્ટ',
        'pa': 'ਮੱਕੀ ਆਮ ਰਸਟ',
        'or': 'ମକା ସାଧାରଣ ମରିଚା'
    },
    'Apple___Apple_scab': {
        'hi': 'सेब का स्कैब रोग',
        'ta': 'ஆப்பிள் ஸ்கேப் நோய்',
        'te': 'ఆపిల్ స్కాబ్ వ్యాధి',
        'kn': 'ಸೇಬು ಸ್ಕಾಬ್ ರೋಗ',
        'ml': 'ആപ്പിൾ സ്കാബ് രോഗം',
        'mr': 'सफरचंद स्कॅब रोग',
        'bn': 'আপেল স্ক্যাব রোগ',
        'gu': 'સફરજન સ્કેબ રોગ',
        'pa': 'ਸੇਬ ਸਕੈਬ ਰੋਗ',
        'or': 'ଆପଲ୍ ସ୍କାବ୍ ରୋଗ'
    },
    'Healthy': {
        'hi': 'स्वस्थ पौधा',
        'ta': 'ஆரோக்கியமான செடி',
        'te': 'ఆరోగ్యకరమైన మొక్క',
        'kn': 'ಆರೋಗ್ಯಕರ ಸಸ್ಯ',
        'ml': 'ആരോഗ്യമുള്ള ചെടി',
        'mr': 'निरोगी रोप',
        'bn': 'সুস্থ উদ্ভিদ',
        'gu': 'તંદુરસ્ત છોડ',
        'pa': 'ਸਿਹਤਮੰਦ ਪੌਦਾ',
        'or': 'ସୁସ୍ଥ ଉଦ୍ଭିଦ'
    },
    'healthy': {
        'hi': 'स्वस्थ पौधा',
        'ta': 'ஆரோக்கியமான செடி',
        'te': 'ఆరోగ్యకరమైన మొక్క',
        'kn': 'ಆರೋಗ್ಯಕರ ಸಸ್ಯ',
        'ml': 'ആരോഗ്യമുള്ള ചെടി',
        'mr': 'निरोगी रोप',
        'bn': 'সুস্থ উদ্ভিদ',
        'gu': 'તંદુરસ્ત છોડ',
        'pa': 'ਸਿਹਤਮੰਦ ਪੌਦਾ',
        'or': 'ସୁସ୍ଥ ଉଦ୍ଭିଦ'
    }
}


# Severity level translations
SEVERITY_TRANSLATIONS = {
    'Mild': {
        'hi': 'हल्का', 'ta': 'லேசானது', 'te': 'తేలికైన',
        'kn': 'ಸೌಮ್ಯ', 'ml': 'മൃദുലം', 'mr': 'सौम्य',
        'bn': 'হালকা', 'gu': 'હળવું', 'pa': 'ਹਲਕਾ', 'or': 'ହାଲକା'
    },
    'Moderate': {
        'hi': 'मध्यम', 'ta': 'மிதமான', 'te': 'మధ్యస్థ',
        'kn': 'ಮಧ್ಯಮ', 'ml': 'മധ്യസ്ഥം', 'mr': 'मध्यम',
        'bn': 'মাঝারি', 'gu': 'મધ્યમ', 'pa': 'ਮੱਧਮ', 'or': 'ମଧ୍ୟମ'
    },
    'High': {
        'hi': 'उच्च', 'ta': 'அதிகம்', 'te': 'అధిక',
        'kn': 'ಹೆಚ್ಚು', 'ml': 'ഉയർന്ന', 'mr': 'उच्च',
        'bn': 'উচ্চ', 'gu': 'ઊંચું', 'pa': 'ਉੱਚ', 'or': 'ଉଚ୍ଚ'
    },
    'Critical': {
        'hi': 'गंभीर', 'ta': 'முக்கியமான', 'te': 'క్లిష్టమైన',
        'kn': 'ನಿರ್ಣಾಯಕ', 'ml': 'നിർണായകം', 'mr': 'गंभीर',
        'bn': 'সংকটপূর্ণ', 'gu': 'ગંભીર', 'pa': 'ਗੰਭੀਰ', 'or': 'ଗମ୍ଭୀର'
    }
}


@lru_cache(maxsize=1000)
def translate_with_google(text, target_lang, source_lang='en'):
    """
    Translate text using Google Translate with caching
    """
    if not GOOGLE_TRANSLATE_AVAILABLE:
        return text
    
    try:
        translator = Translator()
        result = translator.translate(text, src=source_lang, dest=target_lang)
        return result.text
    except Exception as e:
        logger.error(f"Translation error: {str(e)}")
        return text


def translate_disease_name(disease_class, language='en'):
    """
    Translate disease name using static translations
    """
    if language == 'en':
        # Format English name
        return disease_class.replace('___', ' ').replace('_', ' ')
    
    # Try static translation first
    if disease_class in DISEASE_TRANSLATIONS:
        if language in DISEASE_TRANSLATIONS[disease_class]:
            return DISEASE_TRANSLATIONS[disease_class][language]
    
    # Fallback to formatted English name
    return disease_class.replace('___', ' ').replace('_', ' ')


def translate_description(description, language='en'):
    """
    Translate disease description dynamically
    """
    if language == 'en' or not description:
        return description
    
    return translate_with_google(description, language)


def translate_symptoms(symptoms_list, language='en'):
    """
    Translate list of symptoms
    """
    if language == 'en' or not symptoms_list:
        return symptoms_list
    
    translated = []
    for symptom in symptoms_list:
        translated.append(translate_with_google(symptom, language))
    
    return translated


def translate_treatment(treatment_schedule, language='en'):
    """
    Translate treatment schedule
    """
    if language == 'en' or not treatment_schedule:
        return treatment_schedule
    
    translated_schedule = []
    for item in treatment_schedule:
        translated_item = item.copy()
        if 'action' in translated_item:
            translated_item['action'] = translate_with_google(
                translated_item['action'], language
            )
        translated_schedule.append(translated_item)
    
    return translated_schedule


def translate_treatment_schedule(treatment_schedule, language='en'):
    """
    Alias for translate_treatment (for compatibility with app.py)
    """
    return translate_treatment(treatment_schedule, language)


def translate_severity(severity, language='en'):
    """
    Translate severity level
    """
    if language == 'en' or severity not in SEVERITY_TRANSLATIONS:
        return severity
    
    return SEVERITY_TRANSLATIONS[severity].get(language, severity)


def translate_disease_full_info(disease_info, language='en'):
    """
    Translate complete disease information dictionary
    
    Args:
        disease_info: Dictionary with description, symptoms, treatment_schedule
        language: Target language code
    
    Returns:
        Dictionary with translated content
    """
    if language == 'en':
        return disease_info
    
    translated = {}
    
    # Translate description
    if 'description' in disease_info:
        translated['description'] = translate_description(disease_info['description'], language)
    
    # Translate symptoms
    if 'symptoms' in disease_info:
        translated['symptoms'] = translate_symptoms(disease_info['symptoms'], language)
    
    # Translate treatment schedule
    if 'treatment_schedule' in disease_info:
        translated['treatment_schedule'] = translate_treatment(disease_info['treatment_schedule'], language)
    
    # Copy other fields as-is
    for key in disease_info:
        if key not in translated:
            translated[key] = disease_info[key]
    
    return translated


def translate_ui_labels(language='en'):
    """
    Get UI labels in specified language
    """
    ui_labels = {
        'en': {
            'description_label': 'Description',
            'symptoms_label': 'Symptoms',
            'treatment_label': 'Treatment Schedule',
            'day': 'Day',
            'confidence': 'Confidence',
            'severity': 'Severity',
            'healthy_message': 'Good news! Your plant appears healthy and vigorous. No disease detected.'
        },
        'hi': {
            'description_label': 'विवरण',
            'symptoms_label': 'लक्षण',
            'treatment_label': 'उपचार अनुसूची',
            'day': 'दिन',
            'confidence': 'विश्वास',
            'severity': 'गंभीरता',
            'healthy_message': 'अच्छी खबर! आपका पौधा स्वस्थ और मजबूत दिख रहा है। कोई बीमारी नहीं पाई गई।'
        },
        'ta': {
            'description_label': 'விளக்கம்',
            'symptoms_label': 'அறிகுறிகள்',
            'treatment_label': 'சிகிச்சை அட்டவணை',
            'day': 'நாள்',
            'confidence': 'நம்பிக்கை',
            'severity': 'தீவிரம்',
            'healthy_message': 'நல்ல செய்தி! உங்கள் செடி ஆரோக்கியமாகவும் வலுவாகவும் தெரிகிறது. எந்த நோயும் இல்லை.'
        },
        'te': {
            'description_label': 'వివరణ',
            'symptoms_label': 'లక్షణాలు',
            'treatment_label': 'చికిత్స షెడ్యూల్',
            'day': 'రోజు',
            'confidence': 'విశ్వాసం',
            'severity': 'తీవ్రత',
            'healthy_message': 'మంచి వార్త! మీ మొక్క ఆరోగ్యంగా మరియు బలంగా కనిపిస్తోంది. ఎటువంటి వ్యాధి లేదు.'
        },
        'kn': {
            'description_label': 'ವಿವರಣೆ',
            'symptoms_label': 'ಲಕ್ಷಣಗಳು',
            'treatment_label': 'ಚಿಕಿತ್ಸೆ ವೇಳಾಪಟ್ಟಿ',
            'day': 'ದಿನ',
            'confidence': 'ವಿಶ್ವಾಸ',
            'severity': 'ತೀವ್ರತೆ',
            'healthy_message': 'ಒಳ್ಳೆಯ ಸುದ್ದಿ! ನಿಮ್ಮ ಸಸ್ಯ ಆರೋಗ್ಯಕರ ಮತ್ತು ಬಲಿಷ್ಠವಾಗಿ ಕಾಣುತ್ತದೆ. ಯಾವುದೇ ರೋಗ ಕಂಡುಬಂದಿಲ್ಲ.'
        }
    }
    
    return ui_labels.get(language, ui_labels['en'])


def translate_chat_response(message, language='en'):
    """
    Translate chatbot responses
    """
    if language == 'en':
        return message
    
    return translate_with_google(message, language)


def translate_text(text, target_language='en', source_language='en'):
    """
    Translate any text to target language
    
    Args:
        text: Text to translate
        target_language: Target language code (e.g., 'hi', 'ta')
        source_language: Source language code (default: 'en')
    
    Returns:
        Translated text or original if translation fails
    """
    if target_language == 'en' or target_language == source_language:
        return text
    
    return translate_with_google(text, target_language, source_language)


def is_translation_available():
    """
    Check if Google Translate is available
    """
    return GOOGLE_TRANSLATE_AVAILABLE


# Export main functions
__all__ = [
    'get_supported_languages',
    'translate_disease_name',
    'translate_description',
    'translate_symptoms',
    'translate_treatment',
    'translate_treatment_schedule',
    'translate_severity',
    'translate_ui_labels',
    'translate_chat_response',
    'translate_text',
    'translate_disease_full_info',
    'is_translation_available'
]