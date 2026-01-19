// AI FARMING CHATBOT - COMPLETE FRONTEND
// Backend URLs
const API_URL = "http://127.0.0.1:8000";
const PYTHON_API = "http://127.0.0.1:5000";

let currentLanguage = "en";
let currentUser = null;
let uploadedImage = null;
let imageReady = false;
let voiceSignupData = {};
let currentVoiceField = '';

// TRANSLATIONS
const translations = {
  en: {
    appTitle: "AI Farming Assistant",
    welcomeTitle: "Welcome to AI Farming Assistant",
    welcomeText: "Get instant plant disease detection, treatment plans, and farming advice",
    signupBtn: "Create Account",
    loginBtn: "Login",
    signupTitle: "Create Your Account",
    loginTitle: "Login to Your Account",
    chatTitle: "AI Farming Assistant",
    logoutBtn: "Logout",
    voiceSignupTitle: "🎤 Voice Signup for Farmers",
    voiceHowTitle: "📢 How Voice Signup Works",
    voiceStep1: "Step 1: Click “Start Voice Signup” button below",
    voiceStep2: "Step 2: I will ask you questions one by one",
    voiceStep3: "Step 3: Speak clearly after each question",
    voiceStep4: "Step 4: Your account will be created automatically!"
  },

  hi: {
    appTitle: "एआई कृषि सहायक",
    welcomeTitle: "एआई कृषि सहायक में आपका स्वागत है",
    welcomeText: "पौधों की बीमारी की पहचान, उपचार योजना और खेती की सलाह पाएं",
    signupBtn: "खाता बनाएं",
    loginBtn: "लॉगिन करें",
    signupTitle: "अपना खाता बनाएं",
    loginTitle: "अपने खाते में लॉगिन करें",
    chatTitle: "एआई कृषि सहायक",
    logoutBtn: "लॉगआउट",
    voiceSignupTitle: "🎤 किसानों के लिए वॉइस साइनअप",
    voiceHowTitle: "📢 वॉइस साइनअप कैसे काम करता है",
    voiceStep1: "चरण 1: नीचे “Start Voice Signup” बटन पर क्लिक करें",
    voiceStep2: "चरण 2: मैं आपसे एक-एक करके प्रश्न पूछूंगा",
    voiceStep3: "चरण 3: हर प्रश्न के बाद साफ़ बोलें",
    voiceStep4: "चरण 4: आपका खाता अपने आप बन जाएगा!"
  },

  ta: {
    appTitle: "ஏஐ விவசாய உதவியாளர்",
    welcomeTitle: "ஏஐ விவசாய உதவியாளருக்கு வரவேற்கிறோம்",
    welcomeText: "தாவர நோய் கண்டறிதல், சிகிச்சை திட்டம் மற்றும் விவசாய ஆலோசனையை உடனடியாக பெறுங்கள்",
    signupBtn: "கணக்கு உருவாக்கு",
    loginBtn: "உள்நுழை",
    signupTitle: "உங்கள் கணக்கை உருவாக்கவும்",
    loginTitle: "உங்கள் கணக்கில் உள்நுழையவும்",
    chatTitle: "ஏஐ விவசாய உதவியாளர்",
    logoutBtn: "வெளியேறு",
    voiceSignupTitle: "🎤 விவசாயிகளுக்கான குரல் பதிவு",
    voiceHowTitle: "📢 குரல் பதிவு எப்படி வேலை செய்கிறது",
    voiceStep1: "படி 1: கீழே உள்ள “Start Voice Signup” பொத்தானை அழுத்தவும்",
    voiceStep2: "படி 2: நான் கேள்விகளை ஒன்றொன்றாக கேட்பேன்",
    voiceStep3: "படி 3: ஒவ்வொரு கேள்விக்கும் தெளிவாக பேசுங்கள்",
    voiceStep4: "படி 4: உங்கள் கணக்கு தானாக உருவாக்கப்படும்!"
  },

  te: {
    appTitle: "ఏఐ వ్యవసాయ సహాయకుడు",
    welcomeTitle: "ఏఐ వ్యవసాయ సహాయకుడికి స్వాగతం",
    welcomeText: "పంట వ్యాధి గుర్తింపు, చికిత్స ప్రణాళికలు మరియు వ్యవసాయ సలహా వెంటనే పొందండి",
    signupBtn: "ఖాతా సృష్టించండి",
    loginBtn: "లాగిన్",
    signupTitle: "మీ ఖాతాను సృష్టించండి",
    loginTitle: "మీ ఖాతాలో లాగిన్ అవ్వండి",
    chatTitle: "ఏఐ వ్యవసాయ సహాయకుడు",
    logoutBtn: "లాగౌట్",
    voiceSignupTitle: "🎤 రైతుల కోసం వాయిస్ సైన్ అప్",
    voiceHowTitle: "📢 వాయిస్ సైన్ అప్ ఎలా పనిచేస్తుంది",
    voiceStep1: "దశ 1: కింద ఉన్న “Start Voice Signup” బటన్ క్లిక్ చేయండి",
    voiceStep2: "దశ 2: నేను ప్రశ్నలను ఒక్కొక్కటిగా అడుగుతాను",
    voiceStep3: "దశ 3: ప్రతి ప్రశ్న తరువాత స్పష్టంగా మాట్లాడండి",
    voiceStep4: "దశ 4: మీ ఖాతా ఆటోమేటిక్‌గా సృష్టించబడుతుంది!"
  },

  kn: {
    appTitle: "ಎಐ ಕೃಷಿ ಸಹಾಯಕ",
    welcomeTitle: "ಎಐ ಕೃಷಿ ಸಹಾಯಕಕ್ಕೆ ಸ್ವಾಗತ",
    welcomeText: "ರೋಗ ಪತ್ತೆ, ಚಿಕಿತ್ಸೆ ಯೋಜನೆ ಮತ್ತು ಕೃಷಿ ಸಲಹೆ ತಕ್ಷಣ ಪಡೆಯಿರಿ",
    signupBtn: "ಖಾತೆ ರಚಿಸಿ",
    loginBtn: "ಲಾಗಿನ್",
    signupTitle: "ನಿಮ್ಮ ಖಾತೆ ರಚಿಸಿ",
    loginTitle: "ನಿಮ್ಮ ಖಾತೆಗೆ ಲಾಗಿನ್ ಆಗಿ",
    chatTitle: "ಎಐ ಕೃಷಿ ಸಹಾಯಕ",
    logoutBtn: "ಲಾಗ್‌ಔಟ್",
    voiceSignupTitle: "🎤 ರೈತರಿಗೆ ಧ್ವನಿ ಸೈನ್‌ಅಪ್",
    voiceHowTitle: "📢 ಧ್ವನಿ ಸೈನ್‌ಅಪ್ ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ",
    voiceStep1: "ಹಂತ 1: ಕೆಳಗಿನ “Start Voice Signup” ಬಟನ್ ಕ್ಲಿಕ್ ಮಾಡಿ",
    voiceStep2: "ಹಂತ 2: ನಾನು ಒಂದೊಂದಾಗಿ ಪ್ರಶ್ನೆಗಳನ್ನು ಕೇಳುತ್ತೇನೆ",
    voiceStep3: "ಹಂತ 3: ಪ್ರತಿಯೊಂದು ಪ್ರಶ್ನೆಯ ನಂತರ ಸ್ಪಷ್ಟವಾಗಿ ಮಾತನಾಡಿ",
    voiceStep4: "ಹಂತ 4: ನಿಮ್ಮ ಖಾತೆ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಸೃಷ್ಟಿಯಾಗುತ್ತದೆ!"
  },

  ml: {
    appTitle: "എഐ കൃഷി സഹായകൻ",
    welcomeTitle: "എഐ കൃഷി സഹായകനിലേക്ക് സ്വാഗതം",
    welcomeText: "ചെടി രോഗം കണ്ടെത്തൽ, ചികിത്സാ പദ്ധതി, കൃഷി ഉപദേശം എന്നിവ ഉടൻ നേടുക",
    signupBtn: "അക്കൗണ്ട് സൃഷ്ടിക്കുക",
    loginBtn: "ലോഗിൻ",
    signupTitle: "നിങ്ങളുടെ അക്കൗണ്ട് സൃഷ്ടിക്കുക",
    loginTitle: "നിങ്ങളുടെ അക്കൗണ്ടിൽ ലോഗിൻ ചെയ്യുക",
    chatTitle: "എഐ കൃഷി സഹായകൻ",
    logoutBtn: "ലോഗ്ഔട്ട്",
    voiceSignupTitle: "🎤 കർഷകര്ക്കായി വോയ്സ് സൈൻഅപ്പ്",
    voiceHowTitle: "📢 വോയ്സ് സൈൻഅപ്പ് എങ്ങനെ പ്രവർത്തിക്കുന്നു",
    voiceStep1: "പടി 1: താഴെയുള്ള “Start Voice Signup” ബട്ടൺ ക്ലിക്ക് ചെയ്യുക",
    voiceStep2: "പടി 2: ഞാൻ ചോദ്യങ്ങൾ ഒന്നൊന്നായി ചോദിക്കും",
    voiceStep3: "പടി 3: ഓരോ ചോദ്യത്തിനും ശേഷം വ്യക്തമായി സംസാരിക്കുക",
    voiceStep4: "പടി 4: നിങ്ങളുടെ അക്കൗണ്ട് സ്വയം സൃഷ്ടിക്കപ്പെടും!"
  },

  mr: {
    appTitle: "एआय शेती सहाय्यक",
    welcomeTitle: "एआय शेती सहाय्यक मध्ये आपले स्वागत आहे",
    welcomeText: "पिक रोग ओळख, उपचार योजना आणि शेती सल्ला त्वरित मिळवा",
    signupBtn: "खाते तयार करा",
    loginBtn: "लॉगिन",
    signupTitle: "आपले खाते तयार करा",
    loginTitle: "आपल्या खात्यात लॉगिन करा",
    chatTitle: "एआय शेती सहाय्यक",
    logoutBtn: "लॉगआउट",
    voiceSignupTitle: "🎤 शेतकऱ्यांसाठी व्हॉईस साइनअप",
    voiceHowTitle: "📢 व्हॉईस साइनअप कसे काम करते",
    voiceStep1: "पायरी 1: खालील “Start Voice Signup” बटणावर क्लिक करा",
    voiceStep2: "पायरी 2: मी प्रश्न एक-एक करून विचारेन",
    voiceStep3: "पायरी 3: प्रत्येक प्रश्नानंतर स्पष्ट बोला",
    voiceStep4: "पायरी 4: आपले खाते आपोआप तयार होईल!"
  },

  bn: {
    appTitle: "এআই কৃষি সহকারী",
    welcomeTitle: "এআই কৃষি সহকারীতে আপনাকে স্বাগতম",
    welcomeText: "গাছের রোগ শনাক্তকরণ, চিকিৎসা পরিকল্পনা এবং কৃষি পরামর্শ দ্রুত পান",
    signupBtn: "অ্যাকাউন্ট তৈরি করুন",
    loginBtn: "লগইন",
    signupTitle: "আপনার অ্যাকাউন্ট তৈরি করুন",
    loginTitle: "আপনার অ্যাকাউন্টে লগইন করুন",
    chatTitle: "এআই কৃষি সহকারী",
    logoutBtn: "লগআউট",
    voiceSignupTitle: "🎤 কৃষকদের জন্য ভয়েস সাইনআপ",
    voiceHowTitle: "📢 ভয়েস সাইনআপ কীভাবে কাজ করে",
    voiceStep1: "ধাপ ১: নিচের “Start Voice Signup” বাটনে ক্লিক করুন",
    voiceStep2: "ধাপ ২: আমি একে একে প্রশ্ন করব",
    voiceStep3: "ধাপ ৩: প্রতিটি প্রশ্নের পরে পরিষ্কার করে বলুন",
    voiceStep4: "ধাপ ৪: আপনার অ্যাকাউন্ট স্বয়ংক্রিয়ভাবে তৈরি হবে!"
  },

  gu: {
    appTitle: "એઆઈ ખેતી સહાયક",
    welcomeTitle: "એઆઈ ખેતી સહાયકમાં આપનું સ્વાગત છે",
    welcomeText: "પાક રોગ ઓળખ, સારવાર યોજના અને ખેતી સલાહ તરત મેળવો",
    signupBtn: "એકાઉન્ટ બનાવો",
    loginBtn: "લૉગિન",
    signupTitle: "તમારું એકાઉન્ટ બનાવો",
    loginTitle: "તમારા એકાઉન્ટમાં લૉગિન કરો",
    chatTitle: "એઆઈ ખેતી સહાયક",
    logoutBtn: "લૉગઆઉટ",
    voiceSignupTitle: "🎤 ખેડૂતો માટે વૉઇસ સાઇનઅપ",
    voiceHowTitle: "📢 વૉઇસ સાઇનઅપ કેવી રીતે કામ કરે છે",
    voiceStep1: "પગલું 1: નીચે “Start Voice Signup” બટન ક્લિક કરો",
    voiceStep2: "પગલું 2: હું પ્રશ્નો એક એક કરીને પુછીશ",
    voiceStep3: "પગલું 3: દરેક પ્રશ્ન પછી સ્પષ્ટ બોલો",
    voiceStep4: "પગલું 4: તમારું એકાઉન્ટ આપમેળે બની જશે!"
  },

  pa: {
    appTitle: "ਏਆਈ ਖੇਤੀ ਸਹਾਇਕ",
    welcomeTitle: "ਏਆਈ ਖੇਤੀ ਸਹਾਇਕ ਵਿੱਚ ਤੁਹਾਡਾ ਸਵਾਗਤ ਹੈ",
    welcomeText: "ਫਸਲ ਦੀ ਬਿਮਾਰੀ ਪਛਾਣ, ਇਲਾਜ ਯੋਜਨਾ ਅਤੇ ਖੇਤੀ ਸਲਾਹ ਤੁਰੰਤ ਪ੍ਰਾਪਤ ਕਰੋ",
    signupBtn: "ਖਾਤਾ ਬਣਾਓ",
    loginBtn: "ਲਾਗਿਨ",
    signupTitle: "ਆਪਣਾ ਖਾਤਾ ਬਣਾਓ",
    loginTitle: "ਆਪਣੇ ਖਾਤੇ ਵਿੱਚ ਲਾਗਿਨ ਕਰੋ",
    chatTitle: "ਏਆਈ ਖੇਤੀ ਸਹਾਇਕ",
    logoutBtn: "ਲਾਗਆਉਟ",
    voiceSignupTitle: "🎤 ਕਿਸਾਨਾਂ ਲਈ ਵੌਇਸ ਸਾਈਨਅਪ",
    voiceHowTitle: "📢 ਵੌਇਸ ਸਾਈਨਅਪ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ",
    voiceStep1: "ਕਦਮ 1: ਹੇਠਾਂ “Start Voice Signup” ਬਟਨ ਤੇ ਕਲਿੱਕ ਕਰੋ",
    voiceStep2: "ਕਦਮ 2: ਮੈਂ ਤੁਹਾਨੂੰ ਸਵਾਲ ਇਕ-ਇਕ ਕਰਕੇ ਪੁੱਛਾਂਗਾ",
    voiceStep3: "ਕਦਮ 3: ਹਰ ਸਵਾਲ ਤੋਂ ਬਾਅਦ ਸਾਫ਼ ਬੋਲੋ",
    voiceStep4: "ਕਦਮ 4: ਤੁਹਾਡਾ ਖਾਤਾ ਆਪਣੇ ਆਪ ਬਣ ਜਾਵੇਗਾ!"
  }
};

// ===== INITIALIZATION =====
document.addEventListener("DOMContentLoaded", async () => {
  await checkSession();
  setupLanguageSelector();
  updateLanguage();
  setupFormHandlers();
  setupEnterKey();
});

async function checkSession() {
  try {
    const response = await fetch(`${API_URL}/check-session`, { credentials: 'include' });
    const data = await response.json();
    if (data.logged_in) {
      currentUser = data.user;
      showScreen('chatbotScreen');
      document.getElementById('userNameDisplay').textContent = `Welcome, ${data.user.first_name}!`;
      addBotMessage(`Hello ${data.user.first_name}! I'm your AI farming assistant.`);
    } else {
      showScreen('welcomeScreen');
    }
  } catch (error) {
    showScreen('welcomeScreen');
  }
}

function setupLanguageSelector() {
  const select = document.getElementById("languageSelect");
  if (!select) return;

  // ❌ Don't overwrite dropdown options
  // select.innerHTML = '';

  select.addEventListener("change", (e) => {
    currentLanguage = e.target.value;
    localStorage.setItem("selectedLanguage", currentLanguage);
    updateLanguage();
  });

  const savedLang = localStorage.getItem("selectedLanguage");
  if (savedLang) {
    currentLanguage = savedLang;
    select.value = savedLang;
  }
}

function updateLanguage() {
  const t = translations[currentLanguage] || translations.en;
  Object.keys(t).forEach(id => {
    const el = document.getElementById(id);
    if (el) {
      if (el.tagName === 'INPUT' && el.placeholder !== undefined) {
        el.placeholder = t[id];
      } else {
        el.textContent = t[id];
      }
    }
  });
  document.title = t.appTitle;
}

function showScreen(screenId) {
  document.querySelectorAll(".screen").forEach(s => s.classList.remove("active"));
  const screen = document.getElementById(screenId);
  if (screen) screen.classList.add("active");
}

// ===== FORM HANDLERS =====
function setupFormHandlers() {
  const signupForm = document.getElementById("signupForm");
  if (signupForm) {
    signupForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      
      const formData = {
        first_name: document.getElementById("firstname")?.value,
        middle_name: document.getElementById("middlename")?.value || "",
        last_name: document.getElementById("lastname")?.value,
        email: document.getElementById("signup_email")?.value,
        phone: document.getElementById("phone")?.value,
        dob: document.getElementById("dob")?.value,
        age: parseInt(document.getElementById("age")?.value),
        location: document.getElementById("location")?.value,
        state: document.getElementById("state")?.value,
        land_size: parseFloat(document.getElementById("landsize")?.value),
        current_crop: document.getElementById("currentcrop")?.value || "",
        password: document.getElementById("signup_password")?.value
      };
      
      const confirmPassword = document.getElementById("confirm_password")?.value;
      
      if (formData.password !== confirmPassword) {
        alert("Passwords do not match!");
        return;
      }
      
      if (formData.password.length < 6) {
        alert("Password must be at least 6 characters long!");
        return;
      }
      
      try {
        const response = await fetch(`${API_URL}/api/register`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          credentials: 'include',
          body: JSON.stringify(formData)
        });
        
        const data = await response.json();
        
        if (data.success) {
          currentUser = data.user;
          alert("Registration successful! Welcome!");
          showScreen('chatbotScreen');
          document.getElementById('userNameDisplay').textContent = `Welcome, ${data.user.first_name}!`;
          addBotMessage(`Hello ${data.user.first_name}! I'm your AI farming assistant.`);
        } else {
          alert(`Registration failed: ${data.message}`);
        }
      } catch (error) {
        console.error('Registration error:', error);
        alert('Registration failed. Please check your connection and try again.');
      }
    });
  }

  const loginForm = document.getElementById("loginForm");
  if (loginForm) {
    loginForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      
      const email = document.getElementById("login_email")?.value;
      const password = document.getElementById("login_password")?.value;
      
      try {
        const response = await fetch(`${API_URL}/api/login`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          credentials: 'include',
          body: JSON.stringify({ email, password })
        });
        
        const data = await response.json();
        
        if (data.success) {
          currentUser = data.user;
          alert("Login successful!");
          showScreen('chatbotScreen');
          document.getElementById('userNameDisplay').textContent = `Welcome back, ${data.user.first_name}!`;
          addBotMessage(`Welcome back ${data.user.first_name}! How can I help you today?`);
          loadHistory();
        } else {
          alert(`Login failed: ${data.message}`);
        }
      } catch (error) {
        console.error('Login error:', error);
        alert('Login failed. Please check your connection and try again.');
      }
    });
  }
}

async function logout() {
  try {
    const response = await fetch(`${API_URL}/logout`, {
      method: 'POST',
      credentials: 'include'
    });
    
    const data = await response.json();
    
    if (data.success) {
      currentUser = null;
      uploadedImage = null;
      imageReady = false;
      const chatMessages = document.getElementById('chatMessages');
      if (chatMessages) chatMessages.innerHTML = '';
      showScreen('welcomeScreen');
      alert('Logged out successfully!');
    }
  } catch (error) {
    console.error('Logout error:', error);
    alert('Logout failed');
  }
}

// ===== VOICE SIGNUP =====
function checkVoiceSupport() {
  if (!('webkitSpeechRecognition' in window) && !('SpeechRecognition' in window)) {
    alert('⚠️ Voice recognition is not supported in your browser. Please use Chrome, Edge, or Safari.');
    return false;
  }
  return true;
}

function startVoiceSignup() {
  if (!checkVoiceSupport()) return;
  
  showScreen('voiceSignupScreen');
  document.getElementById('voiceQuestionContainer').style.display = 'none';
  document.getElementById('startVoiceBtn').style.display = 'block';
}

function beginVoiceSignupProcess() {
  if (!checkVoiceSupport()) return;
  
  voiceSignupData = {
    firstname: '', middlename: '', lastname: '', email: '', phone: '',
    dob: '', age: '', location: '', state: '', landsize: '', currentcrop: '', password: ''
  };
  
  document.getElementById('voiceQuestionContainer').style.display = 'block';
  document.getElementById('startVoiceBtn').style.display = 'none';
  
  askVoiceQuestion('firstname', 'What is your first name?');
}

function askVoiceQuestion(field, question) {
  currentVoiceField = field;
  
  const questionEl = document.getElementById('voiceQuestion');
  const responseEl = document.getElementById('voiceResponse');
  
  if (questionEl) questionEl.textContent = `❓ ${question}`;
  if (responseEl) responseEl.textContent = '🎤 Listening... Please speak now';
  
  speakText(question);
  
  setTimeout(() => listenForAnswer(field), 2500);
}

function listenForAnswer(field) {
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  const recognition = new SpeechRecognition();
  
  recognition.lang = currentLanguage === 'hi' ? 'hi-IN' : 
                     currentLanguage === 'ta' ? 'ta-IN' :
                     currentLanguage === 'te' ? 'te-IN' :
                     currentLanguage === 'kn' ? 'kn-IN' :
                     currentLanguage === 'ml' ? 'ml-IN' :
                     currentLanguage === 'pa' ? 'pa-IN' :
                     currentLanguage === 'gu' ? 'gu-IN' :
                     currentLanguage === 'bn' ? 'bn-IN' :
                     currentLanguage === 'mr' ? 'mr-IN' : 'en-US';
  recognition.continuous = false;
  recognition.interimResults = false;
  
  recognition.onresult = (event) => {
    const transcript = event.results[0][0].transcript.trim();
    voiceSignupData[field] = transcript;
    
    const responseEl = document.getElementById('voiceResponse');
    if (responseEl) {
      responseEl.textContent = `✅ You said: "${transcript}"`;
    }
    
    setTimeout(() => moveToNextVoiceQuestion(field), 1500);
  };
  
  recognition.onerror = (event) => {
    console.error('Voice recognition error:', event.error);
    const responseEl = document.getElementById('voiceResponse');
    if (responseEl) {
      responseEl.textContent = '❌ Could not hear you. Trying again...';
    }
    setTimeout(() => askVoiceQuestion(field, getQuestionForField(field)), 2000);
  };
  
  recognition.start();
}

function getQuestionForField(field) {
  const questions = {
    firstname: 'What is your first name?',
    middlename: 'What is your middle name? Say skip if none.',
    lastname: 'What is your last name?',
    email: 'What is your email address?',
    phone: 'What is your phone number?',
    dob: 'What is your date of birth? Say it as day month year.',
    age: 'What is your age?',
    location: 'What is your village or location?',
    state: 'What is your state?',
    landsize: 'How many acres of land do you have?',
    currentcrop: 'What crop are you currently growing?',
    password: 'Please say a password for your account.'
  };
  return questions[field] || '';
}

function moveToNextVoiceQuestion(currentField) {
  const fieldOrder = ['firstname', 'middlename', 'lastname', 'email', 'phone', 
                      'dob', 'age', 'location', 'state', 'landsize', 'currentcrop', 'password'];
  
  const currentIndex = fieldOrder.indexOf(currentField);
  
  if (currentIndex < fieldOrder.length - 1) {
    const nextField = fieldOrder[currentIndex + 1];
    askVoiceQuestion(nextField, getQuestionForField(nextField));
  } else {
    completeVoiceSignup();
  }
}

async function completeVoiceSignup() {
  const questionEl = document.getElementById('voiceQuestion');
  const responseEl = document.getElementById('voiceResponse');
  
  if (questionEl) questionEl.textContent = '✅ Voice signup complete!';
  if (responseEl) responseEl.textContent = '⏳ Creating your account...';
  
  speakText('Voice signup complete. Creating your account now.');
  
  const formData = {
    first_name: voiceSignupData.firstname,
    middle_name: voiceSignupData.middlename === 'skip' ? '' : voiceSignupData.middlename,
    last_name: voiceSignupData.lastname,
    email: voiceSignupData.email,
    phone: voiceSignupData.phone,
    dob: new Date().getFullYear() - 30 + '-01-01',
    age: parseInt(voiceSignupData.age) || 25,
    location: voiceSignupData.location,
    state: voiceSignupData.state,
    land_size: parseFloat(voiceSignupData.landsize) || 1.0,
    current_crop: voiceSignupData.currentcrop,
    password: voiceSignupData.password
  };
  
  try {
    const response = await fetch(`${API_URL}/api/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      credentials: 'include',
      body: JSON.stringify(formData)
    });
    
    const data = await response.json();
    
    if (data.success) {
      currentUser = data.user;
      speakText(`Welcome ${data.user.first_name}! Your account is ready.`);
      alert(`✅ Success! Welcome ${data.user.first_name}!`);
      showScreen('chatbotScreen');
      document.getElementById('userNameDisplay').textContent = `Welcome, ${data.user.first_name}!`;
      addBotMessage(`Hello ${data.user.first_name}! I'm ready to help you.`);
    } else {
      speakText('Registration failed. Please try the regular signup form.');
      alert(`❌ Registration failed: ${data.message}`);
      showScreen('signupScreen');
    }
  } catch (error) {
    console.error('Voice signup error:', error);
    speakText('Registration failed. Please try again.');
    alert('Voice signup failed. Please use the regular signup form.');
    showScreen('signupScreen');
  }
}

// ===== VOICE LOGIN =====
function startVoiceLogin() {
  if (!checkVoiceSupport()) return;
  
  speakText('Please say your email address');
  alert('🎤 Voice Login\n\nStep 1: Say your email\nStep 2: Say your password\n\nClick OK to start');
  
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  const recognition = new SpeechRecognition();
  
  recognition.lang = currentLanguage === 'hi' ? 'hi-IN' : 'en-US';
  recognition.continuous = false;
  
  let email = '';
  let password = '';
  let step = 1;
  
  setTimeout(() => recognition.start(), 2000);
  
  recognition.onresult = (event) => {
    const transcript = event.results[0][0].transcript.trim();
    
    if (step === 1) {
      email = transcript;
      speakText('Now please say your password');
      setTimeout(() => {
        step = 2;
        recognition.start();
      }, 2500);
    } else if (step === 2) {
      password = transcript;
      speakText('Processing your login');
      performVoiceLogin(email, password);
    }
  };
  
  recognition.onerror = (event) => {
    console.error('Voice recognition error:', event.error);
    alert('❌ Voice recognition failed. Please try manual login.');
  };
}

async function performVoiceLogin(email, password) {
  try {
    const response = await fetch(`${API_URL}/api/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      credentials: 'include',
      body: JSON.stringify({ email, password })
    });
    
    const data = await response.json();
    
    if (data.success) {
      currentUser = data.user;
      speakText(`Welcome back ${data.user.first_name}!`);
      alert(`✅ Login successful! Welcome back ${data.user.first_name}!`);
      showScreen('chatbotScreen');
      document.getElementById('userNameDisplay').textContent = `Welcome back, ${data.user.first_name}!`;
      addBotMessage(`Welcome back ${data.user.first_name}! How can I help you today?`);
      loadHistory();
    } else {
      speakText('Login failed. Please check your credentials and try again.');
      alert(`❌ Login failed: ${data.message}`);
    }
  } catch (error) {
    console.error('Voice login error:', error);
    speakText('Login failed. Please try again.');
    alert('Voice login failed. Please use the manual login form.');
  }
}

function speakText(text) {
  if ('speechSynthesis' in window) {
    window.speechSynthesis.cancel();
    const utterance = new SpeechSynthesisUtterance(text);
    utterance.lang = currentLanguage === 'hi' ? 'hi-IN' : 
                     currentLanguage === 'ta' ? 'ta-IN' :
                     currentLanguage === 'te' ? 'te-IN' :
                     currentLanguage === 'kn' ? 'kn-IN' :
                     currentLanguage === 'ml' ? 'ml-IN' :
                     currentLanguage === 'pa' ? 'pa-IN' :
                     currentLanguage === 'gu' ? 'gu-IN' :
                     currentLanguage === 'bn' ? 'bn-IN' :
                     currentLanguage === 'mr' ? 'mr-IN' : 'en-US';
    utterance.rate = 0.9;
    window.speechSynthesis.speak(utterance);
  }
}

// ===== CHAT FUNCTIONS =====
function handleImageUpload(event) {
  const file = event.target.files[0];
  if (!file) return;
  
  if (!currentUser) {
    alert('Please login first to analyze plant images!');
    event.target.value = '';
    return;
  }
  
  const reader = new FileReader();
  reader.onload = function(e) {
    const chatMessages = document.getElementById("chatMessages");
    if (!chatMessages) return;
    
    const msg = document.createElement("div");
    msg.className = "chat-message user";
    msg.innerHTML = `
      <div class="chat-bubble user">
        <img src="${e.target.result}" class="uploaded-image-preview" style="max-width: 200px; border-radius: 8px;"/>
        <p>📸 Image uploaded! Press <b>Enter</b> or click <b>Send</b> to analyze.</p>
      </div>`;
    chatMessages.appendChild(msg);
    chatMessages.scrollTop = chatMessages.scrollHeight;
    
    uploadedImage = file;
    imageReady = true;
  };
  reader.readAsDataURL(file);
}

async function analyzePlantImage() {
  if (!uploadedImage) return;
  
  const formData = new FormData();
  formData.append('file', uploadedImage);
  formData.append('language', currentLanguage);
  
  const chatMessages = document.getElementById("chatMessages");
  if (!chatMessages) return;
  
  const loadingMsg = document.createElement("div");
  loadingMsg.className = "chat-message bot";
  loadingMsg.innerHTML = `<div class="chat-bubble bot">🔍 Analyzing your plant image...</div>`;
  chatMessages.appendChild(loadingMsg);
  chatMessages.scrollTop = chatMessages.scrollHeight;
  
  try {
    const response = await fetch(`${PYTHON_API}/predict`, {
      method: 'POST',
      body: formData
    });
    
    const data = await response.json();
    loadingMsg.remove();
    
    if (data.success) {
      const resultMsg = document.createElement("div");
      resultMsg.className = "chat-message bot";
      
      let symptomsHTML = '';
      if (data.symptoms && data.symptoms.length > 0) {
        symptomsHTML = '<br><br><b>🔍 Symptoms:</b><ul>';
        data.symptoms.forEach(symptom => {
          symptomsHTML += `<li>${symptom}</li>`;
        });
        symptomsHTML += '</ul>';
      }
      
      let treatmentHTML = '';
      if (data.treatment_schedule && data.treatment_schedule.length > 0) {
        treatmentHTML = '<br><b>💊 Treatment Schedule:</b><ul>';
        data.treatment_schedule.forEach(step => {
          treatmentHTML += `<li><b>Day ${step.day}:</b> ${step.action}</li>`;
        });
        treatmentHTML += '</ul>';
      }
      
      resultMsg.innerHTML = `
        <div class="chat-bubble bot">
          <h3>🌿 Disease Detection Result</h3>
          <p><b>Disease:</b> ${data.disease}</p>
          <p><b>Confidence:</b> ${data.confidence}%</p>
          <p><b>Severity:</b> ${data.severity}</p>
          <p><b>Description:</b> ${data.description}</p>
          ${symptomsHTML}
          ${treatmentHTML}
        </div>`;
      chatMessages.appendChild(resultMsg);
      chatMessages.scrollTop = chatMessages.scrollHeight;
    } else {
      addBotMessage(`❌ Error: ${data.error || data.message}`);
    }
  } catch (error) {
    loadingMsg.remove();
    console.error('Analysis error:', error);
    addBotMessage('❌ Failed to analyze image. Please try again.');
  }
  
  uploadedImage = null;
  imageReady = false;
}

async function sendMessage() {
  const input = document.getElementById("messageInput");
  const userMessage = input?.value.trim();
  
  if (!userMessage && !imageReady) return;
  
  if (!currentUser) {
    alert('Please login first!');
    return;
  }
  
  if (imageReady && uploadedImage) {
    if (userMessage) {
      addUserMessage(userMessage);
      input.value = "";
    }
    await analyzePlantImage();
    return;
  }
  
  if (userMessage) {
    addUserMessage(userMessage);
    input.value = "";
    
    try {
      const response = await fetch(`${API_URL}/chat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        credentials: 'include',
        body: JSON.stringify({
          message: userMessage,
          language: currentLanguage
        })
      });
      
      const data = await response.json();
      
      if (data.success) {
        addBotMessage(data.response);
      } else {
        addBotMessage('Sorry, I encountered an error. Please try again.');
      }
    } catch (error) {
      console.error('Chat error:', error);
      addBotMessage('Connection error. Please check your internet connection.');
    }
  }
}

function addUserMessage(text) {
  const chatMessages = document.getElementById("chatMessages");
  if (!chatMessages) return;
  
  const msg = document.createElement("div");
  msg.className = "chat-message user";
  msg.innerHTML = `<div class="chat-bubble user">${text}</div>`;
  chatMessages.appendChild(msg);
  chatMessages.scrollTop = chatMessages.scrollHeight;
}

function addBotMessage(text) {
  const chatMessages = document.getElementById("chatMessages");
  if (!chatMessages) return;
  
  const msg = document.createElement("div");
  msg.className = "chat-message bot";
  msg.innerHTML = `<div class="chat-bubble bot">${text}</div>`;
  chatMessages.appendChild(msg);
  chatMessages.scrollTop = chatMessages.scrollHeight;
}

async function loadHistory() {
  try {
    const response = await fetch(`${API_URL}/history?limit=10`, {
      credentials: 'include'
    });
    
    const data = await response.json();
    
    if (data.success && data.history.length > 0) {
      addBotMessage(`📜 You have ${data.count} previous disease detections in your history.`);
    }
  } catch (error) {
    console.log('Could not load history');
  }
}

function startVoiceQuestion() {
  if (!('webkitSpeechRecognition' in window)) {
    alert('Voice recognition not supported in your browser');
    return;
  }
  
  const recognition = new webkitSpeechRecognition();
  recognition.lang = currentLanguage === 'hi' ? 'hi-IN' : 
                     currentLanguage === 'ta' ? 'ta-IN' :
                     currentLanguage === 'te' ? 'te-IN' :
                     currentLanguage === 'kn' ? 'kn-IN' :
                     currentLanguage === 'ml' ? 'ml-IN' :
                     currentLanguage === 'pa' ? 'pa-IN' :
                     currentLanguage === 'gu' ? 'gu-IN' :
                     currentLanguage === 'bn' ? 'bn-IN' :
                     currentLanguage === 'mr' ? 'mr-IN' : 'en-US';
  recognition.continuous = false;
  
  recognition.onresult = (event) => {
    const transcript = event.results[0][0].transcript;
    const input = document.getElementById('messageInput');
    if (input) {
      input.value = transcript;
      sendMessage();
    }
  };
  
  recognition.onerror = (event) => {
    console.error('Speech recognition error:', event.error);
    alert('Voice recognition failed. Please try again.');
  };
  
  recognition.start();
}

function toggleVoiceResponse() {
  alert('Voice response feature coming soon!');
}

function setupEnterKey() {
  const messageInput = document.getElementById("messageInput");
  if (messageInput) {
    messageInput.addEventListener("keypress", (e) => {
      if (e.key === "Enter") {
        e.preventDefault();
        sendMessage();
      }
    });
  }
}

// Export functions to global scope
window.showScreen = showScreen;
window.handleImageUpload = handleImageUpload;
window.sendMessage = sendMessage;
window.logout = logout;
window.startVoiceQuestion = startVoiceQuestion;
window.toggleVoiceResponse = toggleVoiceResponse;
window.startVoiceSignup = startVoiceSignup;
window.beginVoiceSignupProcess = beginVoiceSignupProcess;
window.startVoiceLogin = startVoiceLogin;