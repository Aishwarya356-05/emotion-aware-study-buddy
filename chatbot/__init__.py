from transformers import pipeline
from langdetect import detect, LangDetectException
import requests
import os
import re
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get Gemini API key from environment (optional)
gemini_api_key = os.getenv('GEMINI_API_KEY', None)

# Initialize Gemini if API key is available
gemini_client = None
if gemini_api_key:
    try:
        import google.generativeai as genai
        genai.configure(api_key=gemini_api_key)
        gemini_client = genai.GenerativeModel('gemini-2.0-flash')
        print("[Gemini] API initialized - Using AI-powered responses")
    except ImportError:
        print("[Gemini] library not installed. Install with: pip install google-generativeai")
    except Exception as e:
        print(f"[Gemini] initialization failed: {e}")

# Load pretrained emotion model
    print("Loading emotion detection model...")
try:
    emotion_classifier = pipeline(
        "text-classification",
        model="j-hartmann/emotion-english-distilroberta-base",
        return_all_scores=True
    )
    print("[Emotion] model loaded")
except Exception as e:
    print(f"[Emotion] Error loading model: {e}")
    raise

# Multilingual Indian language responses with context-aware answers
responses_data = {
    "en": {
        "greeting": "Hey there! 👋 I'm your Study Buddy. I'm here to help you with studying. You can ask me for: 1) Study plans, 2) Motivation, 3) Help with topics, 4) Notes, 5) Exam tips! What do you need today? 📚",
        "plan": "Great! Here's a study plan: 1) Break your topic into 5-10 small chapters 2) Study 25 min, rest 5 min (Pomodoro) 3) Take notes while studying 4) Review after 24 hours 5) Practice with problems 📚",
        "motivation": "You've got this! Every small step counts. Start with the easiest topic, build momentum, then tackle harder ones. Consistency > Intensity 💪",
        "help": "I'm here to help! Tell me the subject/topic you need help with, your current level (beginner/intermediate/advanced), and what you're struggling with 🎯",
        "confused": "Don't worry! Here's what to do: 1) Read the concept again slowly 2) Watch a video explanation 3) Write notes in your own words 4) Try simple examples first ✨",
        "tired": "It's normal to feel tired! Take a 10-15 min break: stretch, drink water, take fresh air. When you resume, start with something you enjoy learning 🌟",
        "joy": "Amazing! Keep this energy! Write down what you're learning, teach it to someone, or create flashcards to lock it in memory 🚀",
        "default": "Let's break this down step by step. What specific topic or concept would you like help with? 📖"
    },
    "hi": {
        "greeting": "नमस्ते! 👋 मैं आपका स्टडी बडी हूँ। मैं यहाँ आपको पढ़ाई में मदद करने के लिए हूँ। आप मुझसे पूछ सकते हैं: 1) अध्ययन योजना, 2) प्रेरणा, 3) विषय में मदद, 4) नोट्स, 5) परीक्षा के सुझाव! आपको आज क्या चाहिए? 📚",
        "plan": "शानदार! यह आपका स्टडी प्लान है: 1) अपने विषय को 5-10 छोटे अध्यायों में बाँटें 2) 25 मिनट पढ़ें, 5 मिनट आराम करें 3) पढ़ते समय नोट्स बनाएं 4) 24 घंटे बाद दोहराएं 5) प्रश्नों का अभ्यास करें 📚",
        "motivation": "आप कर सकते हैं! हर छोटा कदम महत्वपूर्ण है। आसान विषय से शुरुआत करें, फिर कठिन विषयों पर जाएं। निरंतरता ही सफलता की कुंजी है 💪",
        "help": "मैं आपकी मदद करने के लिए यहाँ हूँ! बताएं: आपका विषय क्या है, आप किस स्तर पर हैं (शुरुआती/बीच/उन्नत), और किस चीज़ में परेशानी है? 🎯",
        "confused": "चिंता न करें! यह करें: 1) अवधारणा को फिर से धीरे-धीरे पढ़ें 2) वीडियो देखें 3) अपने शब्दों में नोट्स बनाएं 4) आसान उदाहरणों से शुरू करें ✨",
        "tired": "थकना सामान्य है! 10-15 मिनट की ब्रेक लें: स्ट्रेच करें, पानी पिएं, ताज़ी हवा लें। फिर से शुरू करते समय किसी दिलचस्प विषय से शुरू करें 🌟",
        "joy": "शानदार! यह ऊर्जा बनाए रखें! जो सीख रहे हैं उसे लिखें, किसी को सिखाएं, या फ्लैशकार्ड बनाएं 🚀",
        "default": "चलिए इसे धीरे-धीरे समझते हैं। आप किस विशेष विषय में मदद चाहते हैं? 📖"
    },
    "ta": {
        "plan": "சிறந்தது! உங்கள் படிப்பு திட்டம்: 1) உங்கள் பாடத்தை 5-10 சிறிய அத்தியாயங்களாக பிரிக்கவும் 2) 25 நிமிடம் படியுங்கள், 5 நிமிடம் ஓய்வு 3) குறிப்புகள் எழுதுங்கள் 4) 24 மணிக்கு பின் மீண்டும் படியுங்கள் 5) பயிற்சிகளைச் செய்யுங்கள் 📚",
        "motivation": "உனால் முடியும்! ஒவ்வொரு சிறிய படியும் முக்கியம். எளிய பாடங்களிலிருந்து தொடங்கு, பின் கடினமான பாடங்களுக்குச் செல்லு. தொடர்ச்சி = வெற்றி 💪",
        "help": "நான் உனுக்கு உதவ இங்கு இருக்கிறேன்! சொல்லு: உன் பாடம் என்ன, உன் நிலை (ஆரம்ப/நடு/உயர்), என்ன சிரமம்? 🎯",
        "confused": "கவலை படாதே! இதைச் செய்: 1) கருத்தை மீண்டும் படியுங்கள் 2) வீடியோ பார்க்கவும் 3) உங்கள் சொற்களில் குறிப்புகள் எழுதுங்கள் 4) எளிய எடுத்துக்காட்டுகளிலிருந்து தொடங்குங்கள் ✨",
        "tired": "சோர்வாக இருப்பது இயல்பு! 10-15 நிமிட ஓய்வு எடுக்கவும்: நீட்ட செய்யுங்கள், நீர் குடிக்கவும், வெளிப்புற காற்று எடுக்கவும் 🌟",
        "joy": "அசாதாரணம்! இந்த ஆற்றலை தொடர்க! நீங்கள் கற்றவற்றை எழுதுங்கள், யாருக்காவது கற்பிக்கவும், ஃப்ளாஷ் கார্டுகளை உருவாக்குங்கள் 🚀",
        "default": "இதை படிப்படியாக புரிந்துகொள்வோம். உனக்கு எந்த சிறப்பு பாடம் தேவை? 📖"
    },
    "te": {
        "plan": "చక్కగా ఉంది! మీ అధ్యయన ప్రణాళిక: 1) మీ విషయాన్ని 5-10 చిన్న అధ్యాయాలుగా విభజించండి 2) 25 నిమిషాలు చదవండి, 5 నిమిషాలు విశ్రాంతి 3) గమనికలు రాయండి 4) 24 గంటల తర్వాత పునరావృత్తి చేయండి 5) సమస్యలను సాధించండి 📚",
        "motivation": "మీరు చేయవచ్చు! ప్రతిটి చిన్న దశ ముఖ్యం. సులభమైన విషయం నుండి ప్రారంభించండి, కఠినమైన విషయాలకు వెళ్లండి. స్థిరత = సఫలం 💪",
        "help": "నేను సహాయం చేయటానికి ఇక్కడ ఉన్నాను! చెప్పండి: మీ విషయం ఏమిటి, మీ స్థితి (ప్రారంభ/మధ్య/ఉన్నత), సమస్య ఏమిటి? 🎯",
        "confused": "చింతించవద్దు! ఇలా చేయండి: 1) భావనను మళ్లీ చదవండి 2) వీడియో చూడండి 3) మీ సొంత మాటలలో నోట్‌లు రాయండి 4) సులభ ఉదాహరణల నుండి ప్రారంభించండి ✨",
        "tired": "అలసట ఆలోచన సహజం! 10-15 నిమిషాల విశ్రాంతి: సాగిపోయండి, నీరు త్రాగండి, తాజా గాలి పీండి 🌟",
        "joy": "అద్భుతం! ఈ శక్తిని కొనసాగించండి! మీరు నేర్చుకున్నవాటిని రాయండి, ఏదైనా ఒకరికి నేర్పండి, ఫ్లాష్ కార్డులు తయారు చేయండి 🚀",
        "default": "దీన్ని అడుగు అడుగున సమझుకుందాం. మీకు ఎంఛానాంధా సహాయం కావాలి? 📖"
    },
    "mr": {
        "plan": "शानदार! तुमचा अभ्यास योजना: 1) तुमचा विषय 5-10 लहान अध्यायांमध्ये विभाजित करा 2) 25 मिनिटे पढा, 5 मिनिटे विश्रांती घ्या 3) नोट्स बनवा 4) 24 तासांनंतर पुनरावृत्ती करा 5) प्रश्नांचा सराव करा 📚",
        "motivation": "तू करू शकतोस! प्रत्येक लहान पाऊल महत्वाचा आहे. सोप्या विषयाने सुरुवात करा, नंतर कठीण विषयांकडे जा. सातत्य = यश 💪",
        "help": "मी तुला मदत करण्यासाठी येथे आहे! सांग: तुमचा विषय काय आहे, तुम्ही कोणत्या स्तरावर आहात (शुरुवात/मध्य/उन्नत), काय अडचण आहे? 🎯",
        "confused": "चिंता करू नकोस! हे करा: 1) संकल्पना पुन्हा वाचा 2) व्हिडिओ पहा 3) तुमच्या शब्दांमध्ये नोट्स लिहा 4) सोप्या उदाहरणांपासून सुरुवात करा ✨",
        "tired": "थकणे स्वाभाविक आहे! 10-15 मिनिटांची विश्रांती घ्या: स्ट्रेच करा, पाणी पिया, ताज़ी हवा घ्या 🌟",
        "joy": "अद्भुत! ही शक्ती कायम राखा! तुम्ही जे शিकले ते लिहा, कोणाला शिकवा, किंवा फ्लॅशकार्ड बनवा 🚀",
        "default": "चला हे पायाभूत समजून घेऊया. तुला कोणत्या विशेष विषयात मदत हवी? 📖"
    },
    "kn": {
        "plan": "ಒತ್ತಗಳು! ಇಲ್ಲಿ ನಿಮ್ಮ ಅಧ್ಯಯನ ಯೋಜನೆ: 1) ನಿಮ್ಮ ವಿಷಯವನ್ನು 5-10 ಪ್ರಮುಖ ಅಧ್ಯಾಯಗಳಾಗಿ ವಿಭಜಿಸಿ 2) 25 ನಿಮಿಷಗಳು ಓದಿ, 5 ನಿಮಿಷಗಳು ವಿಶ್ರಾಂತಿ ನಿಯಿ 3) ಟಿಪ್ಪಣಿಗಳನ್ನು ತೆಗೆದುಕೊಳ್ಳಿ 4) 24 ಗಂಟೆಗಳ ನಂತರ ಪುನರಾವರ್ತಿಸಿ 5) ಸಮಸ್ಯೆಗಳನ್ನು ಅಭ್ಯಾಸ ಮಾಡಿ 📚",
        "motivation": "ನೀವು ಮಾಡಬಹುದು! ಪ್ರತಿಯೊಂದು ಚಿಕ್ಕ ಹೆಜ್ಜೆ ಮುಖ್ಯ. ಸುಲಭ ವಿಷಯದಿಂದ ಪ್ರಾರಂಭಿಸಿ, ನಂತರ ಕಠಿಣವಾದ ವಿಷಯಗಳಿಗೆ ಹೋಗಿ. ಸ್ಥಿರತೆ = ಯಶಸ್ಸು 💪",
        "help": "ನಾನು ನಿಮಗೆ ಸಹಾಯ ಮಾಡಲು ಇಲ್ಲಿ ಇದ್ದೇನೆ! ಹೇಳಿ: ನಿಮ್ಮ ವಿಷಯ ಏನು, ನೀವು ಯಾವ ಹಂತದಲ್ಲಿರುವಿರಿ (ಪ್ರಾರಂಭ/ಮಧ್ಯಮ/ಮುಂದುವರಿದ), ಸಮಸ್ಯೆ ಏನು? 🎯",
        "confused": "ಚಿಂತೆ ಬೇಡ! ಇದನ್ನು ಮಾಡಿ: 1) ಪರಿಕಲ್ಪನೆಯನ್ನು ಮತ್ತೆ ಓದಿ 2) ವೀಡಿಯೋ ವೀಕ್ಷಿಸಿ 3) ನಿಮ್ಮ ಸ್ವಂತ ಪದಗಳಲ್ಲಿ ಟಿಪ್ಪಣಿ ಬರೆಯಿರಿ 4) ಸುಲಭ ಉದಾಹರಣೆಗಳಿಂದ ಪ್ರಾರಂಭಿಸಿ ✨",
        "tired": "ದಣಿದುಹೋಗುವುದು ಸಾಮಾನ್ಯ! 10-15 ನಿಮಿಷಗಳ ವಿಶ್ರಾಂತಿ ನಿಯಿ: ಸ್ಟ್ರೆಚ್ ಮಾಡಿ, ನೀರು ಕುಡಿಯಿರಿ, ತಾಜಾ ಗಾಳಿ ಇಸಿ 🌟",
        "joy": "ಅದ್ಭುತ! ಈ ಶಕ್ತಿ ಮುಂದುವರಿಸಿ! ನೀವು ಕಲಿತದನ್ನು ಬರೆಯಿರಿ, ಯಾರನಿದಕ್ಕಾದರೂ ಕಲಿಸಿ, ಫ್ಲ್ಯಾಶ್ ಕಾರ್ಡ್ ಮಾಡಿ 🚀",
        "default": "ಇದನ್ನು ಹಂತ ಹಂತವಾಗಿ ಅರ್ಥ ಮಾಡೋಣ. ನೀವು ಯಾವ ನಿರ್ದಿಷ್ಟ ವಿಷಯದಲ್ಲಿ ಸಹಾಯ ಬಯಸುತ್ತೀರಿ? 📖"
    }
}

# Topic -> curated resource links (title, url)
topics_resources = {
    "python": [
        {"title": "Official Python Tutorial", "url": "https://docs.python.org/3/tutorial/"},
        {"title": "W3Schools Python Tutorial", "url": "https://www.w3schools.com/python/"},
        {"title": "Real Python - Beginner", "url": "https://realpython.com/start-here/"}
    ],
    "c": [
        {"title": "C Programming - Tutorialspoint", "url": "https://www.tutorialspoint.com/cprogramming/index.htm"},
        {"title": "GeeksforGeeks C Language", "url": "https://www.geeksforgeeks.org/c-programming-language/"}
    ],
    "math": [
        {"title": "Khan Academy - Mathematics", "url": "https://www.khanacademy.org/math"},
        {"title": "MIT OpenCourseWare - Mathematics", "url": "https://ocw.mit.edu/search/ocwsearch.htm?q=mathematics"}
    ],
    "linear algebra": [
        {"title": "3Blue1Brown - Essence of Linear Algebra (YouTube)", "url": "https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab"},
        {"title": "MIT OpenCourseWare - Linear Algebra", "url": "https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/"}
    ],
    "machine learning": [
        {"title": "Andrew Ng - Machine Learning (Coursera)", "url": "https://www.coursera.org/learn/machine-learning"},
        {"title": "Fast.ai - Practical Deep Learning", "url": "https://www.fast.ai"}
    ],
    "data structures": [
        {"title": "GeeksforGeeks - Data Structures", "url": "https://www.geeksforgeeks.org/data-structures/"},
        {"title": "Visualgo", "url": "https://visualgo.net/en"}
    ],
    "algorithms": [
        {"title": "Intro to Algorithms - MIT OpenCourseWare", "url": "https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-fall-2011/"},
        {"title": "GeeksforGeeks - Algorithms", "url": "https://www.geeksforgeeks.org/fundamentals-of-algorithms/"}
    ]
}

def detect_topic(text):
    t = text.lower()
    # Sort keys by length in descending order to match "machine learning" before "c"
    sorted_topics = sorted(topics_resources.keys(), key=len, reverse=True)
    
    for key in sorted_topics:
        # Use (?:^|\s) instead of \b for more robust matching
        pattern = r'(?:^|\s)(' + re.escape(key) + r')(?:$|\s|[.,!?])'
        if re.search(pattern, t):
            return key
            
    # check some common keywords
    if re.search(r'\b(loop|for|while)\b', t):
        return "python"
    
    if re.search(r'\b(array|linked|stack|queue)\b', t):
        return "data structures"
        
    return None

def detect_language(text):
    """Detect the language of the input text"""
    try:
        lang = detect(text)
        return lang if lang in responses_data else "en"
    except LangDetectException:
        return "en"

def detect_intent(text):
    """Detect what the student is asking for"""
    text_lower = text.lower()
    
    # Helper function for regex matching
    def check_keywords(patterns, text):
        # Use (?:^|\s) instead of \b for Indian languages where \b might fail
        # Also include basic punctuation in lookahead/lookbehind if needed, simple approach:
        pattern = r'(?:^|\s)(' + '|'.join(map(re.escape, patterns)) + r')(?:$|\s|[.,!?])'
        return bool(re.search(pattern, text))
    
    # Check for greetings first
    if check_keywords(['hello', 'hi', 'hey', 'hii', 'hiii', 'namaste', 'नमस्ते', 'नमस्कार', 'வணக்கம்', 'హలో', 'నమస్కారం', 'नमस्कार', 'hi there', 'hello there', 'hey there', 'ಹಾಯ್', 'ಹಲೋ', 'ನಮಸ್ಕಾರ', 'ಶುಭೋದಯ', 'নমস্কার'], text_lower):
        return "greeting"
    
    # Check for plan/strategy related queries
    if check_keywords(['plan', 'strategy', 'how to', 'schedule', 'timetable', 'routine', 'start', 'tips', 'योजना', 'रणनीति', 'शुरुआत', 'समय', 'plan', 'planning', 'strategy for'], text_lower):
        return "plan"
    
    # Check for motivation/encouragement queries
    if check_keywords(['motivate', 'motivation', 'tired', 'bored', 'not interested', 'lazy', 'प्रेरणा', 'प्रेरित', 'थक', 'बोर', 'इच्छा', 'मन नहीं', 'don\'t feel like', 'not in mood', 'not in a mood'], text_lower):
        return "motivation"
    
    # Check for help/explanation queries - EXPANDED
    if check_keywords(['help', 'explain', 'understand', 'what is', 'how does', 'समझा', 'समझ', 'सिखा', 'बताओ', 'मदद', 'notes', 'note', 'summary', 'make notes', 'create notes', 'simple notes', 'explanation', 'teach me', 'teach', 'learn', 'guide', 'tutorial'], text_lower):
        return "help"
    
    # Check for confusion queries
    if check_keywords(['confused', 'confusing', 'don\'t understand', 'difficult', 'hard', 'confuse', 'समझ नहीं', 'confusion', 'कठिन', 'मुश्किल', 'unclear', 'not clear'], text_lower):
        return "confused"
    
    # Check for tiredness/fatigue
    if check_keywords(['tired', 'exhausted', 'fatigue', 'sleepy', 'tired of', 'थक', 'नींद', 'सोना', 'थकान', 'थका', 'sleep', 'rest', 'break'], text_lower):
        return "tired"
    
    return "default"

def get_response(text):
    try:
        # Detect language
        detected_lang = detect_language(text)

        # Detect emotion
        result = emotion_classifier(text)

        # Extract emotion label
        if isinstance(result, list) and len(result) > 0:
            if isinstance(result[0], list):
                scores = result[0]
                emotion = max(scores, key=lambda x: x['score'])['label']
            elif isinstance(result[0], dict):
                emotion = result[0]['label']
            else:
                emotion = "neutral"
        else:
            emotion = "neutral"

        # Detect intent for context-aware response
        intent = detect_intent(text)

        # Try to detect topic and attach resources
        topic = detect_topic(text)
        resources = topics_resources.get(topic, []) if topic else []

        # If Gemini is available, use it for all responses (ChatGPT-like behavior)
        response = ""
        if gemini_client:
            try:
                # Create a comprehensive prompt for Gemini
                gemini_prompt = f"""
You are a supportive and intelligent study companion. Your goal is to help the user learn effectively and stay motivated.

User's input: "{text}"
Detected Emotion: {emotion}
User Intent: {intent} (Guide your response style based on this)

Guidelines:
- **Be Educational & Clear**: If explaining a concept, break it down simply. Use analogies if helpful.
- **Structure is Good**: Use bullet points, numbered lists, or bold text to make answers easy to read.
- **Encourage & Motivate**: If the user is stressed or tired, be empathetic and encouraging.
- **No strict length limit**: Explain as much as needed to be helpful, but avoid being overwhelmingly long unless necessary for a complex topic.
- **Tone**: Friendly, professional, and patient.

Respond directly to the user in a helpful manner."""
                # Get Gemini response
                gemini_response = gemini_client.generate_content(gemini_prompt)
                if gemini_response.text:
                    response = gemini_response.text.strip()
            except Exception as e:
                print(f"[Gemini] error: {e}")
                response = ""
        
        # If Gemini didn't work or is not available, use predefined responses
        if not response:
            lang_responses = responses_data.get(detected_lang, responses_data["en"])
            if intent in lang_responses:
                response = lang_responses[intent]
            elif emotion in lang_responses:
                response = lang_responses[emotion]
            else:
                response = lang_responses["default"]

        # Add relevant websites based on keywords in the query
        if not resources:
            resources = suggest_websites(text, detected_lang)

        return emotion, response, detected_lang, resources
    except Exception as e:
        print(f"Error in get_response: {e}")
        import traceback
        traceback.print_exc()
        return "neutral", "Let's study together!", "en", []


def suggest_websites(text, language):
    """
    Suggest relevant websites based on the user's query keywords
    Works like ChatGPT by providing useful resource links with descriptions
    """
    text_lower = text.lower()
    websites = []
    
    # Linear Algebra & Mathematics
    if re.search(r'(?:^|\s)(linear algebra|matrices|vectors|eigenvalues|linear equations)(?:$|\s|[.,!?])', text_lower):
        websites.extend([
            {"title": "3Blue1Brown - Essence of Linear Algebra", "url": "https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab"},
            {"title": "Khan Academy - Linear Algebra", "url": "https://www.khanacademy.org/math/linear-algebra"},
            {"title": "MIT OpenCourseWare - Linear Algebra", "url": "https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/"},
            {"title": "NumPy Linear Algebra Documentation", "url": "https://numpy.org/doc/stable/reference/linalg.html"}
        ])
    
    # Science & Technology
    elif re.search(r'(?:^|\s)(python|programming|code|javascript|java|coding)(?:$|\s|[.,!?])', text_lower):
        websites.extend([
            {"title": "Stack Overflow - Programming Q&A", "url": "https://stackoverflow.com"},
            {"title": "GitHub - Code Repository", "url": "https://github.com"},
            {"title": "W3Schools - Web Development", "url": "https://www.w3schools.com"},
            {"title": "LeetCode - Coding Practice", "url": "https://leetcode.com"}
        ])
    
    elif re.search(r'(?:^|\s)(c programming|c language|encoder|data structures)(?:$|\s|[.,!?])', text_lower):
        websites.extend([
            {"title": "GeeksforGeeks - C Language", "url": "https://www.geeksforgeeks.org/c-programming-language/"},
            {"title": "TutorialsPoint - C Programming", "url": "https://www.tutorialspoint.com/cprogramming/"},
            {"title": "HackerRank - C Challenges", "url": "https://www.hackerrank.com/domains/c"},
        ])
    
    elif re.search(r'(?:^|\s)(machine learning|ai|artificial intelligence|neural networks|deep learning)(?:$|\s|[.,!?])', text_lower):
        websites.extend([
            {"title": "Kaggle - ML Datasets & Competitions", "url": "https://www.kaggle.com"},
            {"title": "TensorFlow - Official Documentation", "url": "https://www.tensorflow.org"},
            {"title": "Fast.ai - Practical Deep Learning", "url": "https://www.fast.ai"},
            {"title": "Andrew Ng ML Course - Coursera", "url": "https://www.coursera.org/learn/machine-learning"}
        ])
    
    elif re.search(r'(?:^|\s)(data science|pandas|data analysis|statistics)(?:$|\s|[.,!?])', text_lower):
        websites.extend([
            {"title": "Kaggle - Data Science Projects", "url": "https://www.kaggle.com"},
            {"title": "Pandas Documentation", "url": "https://pandas.pydata.org/"},
            {"title": "DataCamp - Data Science Courses", "url": "https://www.datacamp.com"},
            {"title": "Mode Analytics - SQL Tutorial", "url": "https://mode.com/sql-tutorial/"}
        ])
    
    # General Knowledge
    elif re.search(r'(?:^|\s)(wikipedia|history|biography|facts|information|prime minister|india)(?:$|\s|[.,!?])', text_lower):
        websites.extend([
            {"title": "Wikipedia - Encyclopedia", "url": "https://www.wikipedia.org"},
            {"title": "Britannica - Reference", "url": "https://www.britannica.com"},
            {"title": "BBC Learning - Educational Content", "url": "https://www.bbc.com/bitesize"}
        ])
    
    # Video Learning & Courses
    elif re.search(r'(?:^|\s)(how to|tutorial|video|learn|course|class|lecture)(?:$|\s|[.,!?])', text_lower):
        websites.extend([
            {"title": "YouTube - Video Learning", "url": "https://www.youtube.com"},
            {"title": "Coursera - Online Courses", "url": "https://www.coursera.org"},
            {"title": "Udemy - Tutorials & Courses", "url": "https://www.udemy.com"},
            {"title": "edX - University Courses", "url": "https://www.edx.org"}
        ])
    
    # General Search & Reference
    else:
        websites.extend([
            {"title": "Google - Search Engine", "url": "https://www.google.com"},
            {"title": "YouTube - Video Learning", "url": "https://www.youtube.com"},
            {"title": "GeeksforGeeks - Tutorials", "url": "https://www.geeksforgeeks.org"},
            {"title": "Wikipedia - Reference", "url": "https://www.wikipedia.org"}
        ])
    
    # Remove duplicates while preserving order
    seen = set()
    unique_websites = []
    for site in websites:
        if site['url'] not in seen:
            seen.add(site['url'])
            unique_websites.append(site)

    # Validate URLs quickly (head request) and return reachable ones first
    validated = []
    for site in unique_websites:
        url = site.get('url')
        try:
            r = requests.head(url, timeout=3, allow_redirects=True)
            if r.status_code and r.status_code < 400:
                validated.append(site)
        except Exception:
            # If HEAD fails (some sites block HEAD), try GET small
            try:
                r = requests.get(url, timeout=3)
                if r.status_code and r.status_code < 400:
                    validated.append(site)
            except Exception:
                # skip unreachable site
                continue

    # Fall back to unvalidated list if validation removed everything
    final = validated if validated else unique_websites

    return final[:5]  # Return top 5 most relevant and reachable websites
