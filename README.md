# 🧠 Study Buddy - Emotion-Aware Learning Companion

A Flask-based intelligent chatbot that helps students with personalized study support using emotion detection, language recognition, and resource recommendations.

---

## 📦 **Libraries & Dependencies**

### Core Libraries

| Library | Purpose | Version |
|---------|---------|---------|
| **Flask** | Web framework for building the server | Latest |
| **transformers** | HuggingFace library for AI models (emotion detection) | Latest |
| **torch** | PyTorch - deep learning backend for transformers | Latest |
| **langdetect** | Detects language of input text | Latest |

### What Each Does:

1. **Flask**: Creates a web server that listens on `http://127.0.0.1:5000`
   - Handles GET requests (show welcome page)
   - Handles POST requests (process user messages)

2. **transformers**: Downloads pre-trained emotion detection model
   - Model: `j-hartmann/emotion-english-distilroberta-base`
   - Detects 6 emotions: joy, sadness, anger, fear, surprise, neutral

3. **torch**: Runs the transformer model on your computer
   - Performs AI inference (processing)
   - 329MB model loaded at startup

4. **langdetect**: Identifies language with 99% accuracy
   - Detects: English, Hindi, Tamil, Telugu, Marathi, Bengali, Kannada

---

## 🏗️ **Project Structure**

```
chatbot/
├── app/
│   └── backend/
│       └── app.py              # Flask server (main entry point)
├── chatbot/
│   └── __init__.py             # Core AI logic (emotion, language, responses)
├── templates/
│   └── index.html              # Chat UI (HTML template)
├── static/
│   └── style.css               # Chat styling (gradients, animations)
├── .venv/                       # Virtual environment (dependencies)
└── README.md                    # This file
```

---

## 🔑 **Key Functions Explained**

### **1. In `chatbot/__init__.py` (Core Brain)**

#### **`detect_language(text)`**
```python
def detect_language(text):
    """Detect the language of the input text"""
    lang = detect(text)  # Uses langdetect library
    return lang if lang in responses_data else "en"
```
**What it does**: Identifies if user is typing in English, Hindi, Tamil, etc.
**Example**:
- Input: "नमस्ते" → Output: "hi" (Hindi)
- Input: "Hello" → Output: "en" (English)

---

#### **`detect_intent(text)`**
```python
def detect_intent(text):
    """Detect what the student is asking for"""
    if "hello" in text.lower():
        return "greeting"
    elif "plan" in text.lower():
        return "plan"
    elif "tired" in text.lower():
        return "motivation"
    # ... more patterns
```
**What it does**: Figures out WHAT the user wants
**Intents detected**:
- `greeting`: "hello", "hi", "hey" → Show introduction
- `plan`: "give me a plan", "strategy" → Study plan
- `motivation`: "tired", "lazy", "unmotivated" → Encouragement
- `help`: "explain", "notes", "teach" → Learning help
- `confused`: "don't understand", "confused" → Confusion help
- `tired`: "tired", "sleepy" → Rest suggestions

---

#### **`detect_emotion(text)` (via `emotion_classifier`)**
```python
result = emotion_classifier(text)  # Uses transformer model
emotion = max(scores, key=lambda x: x['score'])['label']
```
**What it does**: Detects the EMOTION behind the message
**Emotions detected**:
- 😊 **joy** - "I love learning!"
- 😢 **sadness** - "I'm stressed about exams"
- 😡 **anger** - "This is frustrating!"
- 😨 **fear** - "I'm worried about the test"
- 😲 **surprise** - "Wow, that's interesting!"
- 😐 **neutral** - "Can you help me?"

---

#### **`detect_topic(text)`**
```python
def detect_topic(text):
    t = text.lower()
    if "python" in t:
        return "python"
    elif "data structures" in t:
        return "data structures"
    # ... more topics
```
**What it does**: Identifies the SUBJECT the user wants to study
**Topics recognized**:
- "python" → Links to Python tutorials
- "c" → C programming resources
- "data structures" → DS/Algo resources
- "algorithms" → Algorithm resources

---

#### **`get_response(text)` - THE MAIN FUNCTION**
```python
def get_response(text):
    """Main orchestration function"""
    # Step 1: Detect language
    detected_lang = detect_language(text)
    
    # Step 2: Detect emotion
    emotion = emotion_classifier(text)
    
    # Step 3: Detect what user wants (intent)
    intent = detect_intent(text)
    
    # Step 4: Detect topic
    topic = detect_topic(text)
    resources = topics_resources.get(topic, [])
    
    # Step 5: Build response in detected language
    lang_responses = responses_data.get(detected_lang, responses_data["en"])
    
    # Step 6: Return everything
    return emotion, response, detected_lang, resources
```

**Flow**: Input → Language → Emotion → Intent → Topic → Response → Resources

---

### **2. In `app/backend/app.py` (Flask Server)**

#### **`@app.route("/", methods=["GET", "POST"])`**
```python
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "GET":
        # Show welcome page
        return render_template("index.html", emotion="", response="")
    
    elif request.method == "POST":
        # Get user message
        user_input = request.form.get("message", "")
        
        # Call chatbot brain
        emotion, response, language, resources = get_response(user_input)
        
        # Return with response
        return render_template("index.html", 
                             emotion=emotion,
                             response=response,
                             language=language,
                             resources=resources)
```

**What it does**: Handles web requests
- **GET** (opening the page): Show empty chat with welcome message
- **POST** (sending message): Process message and show response

---

### **3. In `templates/index.html` (Frontend)**

```html
<div class="chat-messages" id="chatMessages">
    {% if response %}
        <!-- Show user message -->
        <div class="message user-message">
            <div class="message-bubble">{{ last_message }}</div>
        </div>
        
        <!-- Show bot response -->
        <div class="message bot-message">
            <span class="emotion-badge">{{ emotion }}</span>  ← Emotion
            <span class="language-badge">{{ language }}</span> ← Language
            <div class="message-bubble">{{ response }}</div>
            
            <!-- Show resources if found -->
            {% if resources %}
                <div class="resource-list">
                    {% for r in resources %}
                        <a href="{{ r.url }}" target="_blank">
                            {{ r.title }}
                        </a>
                    {% endfor %}
                </div>
            {% endif %}
        </div>
    {% endif %}
</div>
```

**What it does**: Renders the chat UI using Jinja2 templating

---

## 📊 **Data Structures**

### **`responses_data` Dictionary**
```python
responses_data = {
    "en": {
        "greeting": "Hey there! I'm your Study Buddy...",
        "plan": "Great! Here's a study plan: 1) Break your topic...",
        "help": "I'm here to help! Tell me the subject...",
        # ... 7 languages with similar structure
    },
    "hi": { ... },
    "ta": { ... },
    # ... etc
}
```
**Purpose**: Stores all response messages in 7 Indian languages

---

### **`topics_resources` Dictionary**
```python
topics_resources = {
    "python": [
        {"title": "Official Python Tutorial", "url": "https://docs.python.org/3/tutorial/"},
        {"title": "W3Schools Python", "url": "https://www.w3schools.com/python/"},
        {"title": "Real Python", "url": "https://realpython.com/start-here/"}
    ],
    "c": [ ... ],
    "data structures": [ ... ],
    # ... etc
}
```
**Purpose**: Maps topics to curated learning resources

---

## 🔄 **Complete Message Flow**

```
USER TYPES: "Can you help me study python? I'm stressed"
                    ↓
        [1] DETECT LANGUAGE → "en" (English)
                    ↓
        [2] DETECT EMOTION → "sadness" (stressed)
                    ↓
        [3] DETECT INTENT → "help" (wants learning help)
                    ↓
        [4] DETECT TOPIC → "python" (study topic)
                    ↓
        [5] GET RESOURCES → [3 Python tutorial links]
                    ↓
        [6] BUILD RESPONSE → "I'm here to help! Tell me..."
                    ↓
        [7] RENDER IN UI:
            - Emotion badge: "sadness"
            - Language badge: "en"
            - Response: "I'm here to help..."
            - Resources: [Links to tutorials]
```

---

## 🌐 **Supported Languages**

| Language | Code | Example |
|----------|------|---------|
| English | en | "Hello" |
| हिंदी (Hindi) | hi | "नमस्ते" |
| தமிழ் (Tamil) | ta | "வணக்கம்" |
| తెలుగు (Telugu) | te | "నమస్కారం" |
| मराठी (Marathi) | mr | "नमस्कार" |
| বাংলা (Bengali) | bn | "নমস্কার" |
| ಕನ್ನಡ (Kannada) | kn | "ಹಲೋ" |

---

## 🎯 **How to Use**

### **Start the Server**
```bash
cd C:\Users\aishw\OneDrive\Desktop\chatbot
C:\Users\aishw\OneDrive\Desktop\chatbot\.venv\Scripts\python.exe app/backend/app.py
```

### **Open in Browser**
```
http://127.0.0.1:5000
```

### **Try These Messages**
| Message | Expected Output |
|---------|-----------------|
| "hello" | Greeting + introduction |
| "can u help me with python" | Help message + Python resources |
| "give me a study plan" | Detailed study plan (Pomodoro technique) |
| "i'm tired" | Rest suggestions |
| "नमस्ते" | Response in Hindi |
| "i love studying" | Positive encouragement |

---

## 🚀 **How It Works Behind the Scenes**

### **1. Model Loading (Startup)**
```python
emotion_classifier = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    return_all_scores=True
)
```
- Downloads 329MB pre-trained model from HuggingFace
- Loads into RAM
- Takes ~5-10 seconds on first startup

### **2. Inference (Per Message)**
```python
result = emotion_classifier("your message here")
# Returns: [{"label": "joy", "score": 0.92}, {"label": "sadness", "score": 0.05}, ...]
emotion = max(result, key=lambda x: x['score'])['label']  # Pick highest score
```

### **3. Web Request Flow**
```
Browser (HTTP) 
    ↓ POST /
Flask Server (app.py)
    ↓
Chatbot Brain (chatbot/__init__.py)
    ↓
ML Model (transformers)
    ↓
Response Back to Browser
    ↓
Renders HTML with Jinja2
```

---

## 📈 **Emotion Detection Accuracy**

The model uses **DistilRoBERTa** - a lightweight version of RoBERTa transformer:
- **Model size**: 329MB
- **Accuracy**: ~90% on emotion detection
- **Speed**: <100ms per message
- **Languages**: English (needs English or translated text for best results)

---

## 🎨 **UI Components**

### **CSS Features Used**
- **Gradient background**: Purple blend (#667eea → #764ba2)
- **Animations**: 
  - Fade-in for messages
  - Hover effects on buttons
  - Transform on resource links
- **Responsive design**: Works on mobile and desktop
- **Custom scrollbar**: Styled with gradient color

### **HTML Elements**
- **Chat messages container**: Flexbox layout
- **User message bubble**: Right-aligned, blue
- **Bot message bubble**: Left-aligned, gray
- **Emotion badge**: Shows detected emotion
- **Language badge**: Shows detected language
- **Resource links**: Styled with hover effects

---

## 🔧 **Configuration**

### **Server Settings** (in `app.py`)
```python
app.run(
    host='127.0.0.1',      # Localhost only
    port=5000,              # Port number
    debug=False,            # Production mode
    threaded=True           # Handle multiple requests
)
```

### **Model Settings** (in `chatbot/__init__.py`)
```python
emotion_classifier = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",  # Model name
    return_all_scores=True  # Return all emotion scores
)
```

---

## 🐛 **Troubleshooting**

| Error | Solution |
|-------|----------|
| "Connection refused" | Check if server is running: `ps aux \| grep python` |
| "Module not found" | Install dependencies: `pip install -r requirements.txt` |
| "Port already in use" | Kill process: `taskkill /F /IM python.exe` |
| "Model download fails" | Check internet connection and HuggingFace access |

---

## 📝 **Example Conversation**

```
User: "can u help me studying python beginner"
↓
[Language: en, Emotion: neutral, Intent: help, Topic: python]
↓
Bot: "I'm here to help! Tell me the subject/topic you need help with, 
      your current level (beginner/intermediate/advanced), and what 
      you're struggling with 🎯"
↓
Resources:
- Official Python Tutorial (https://docs.python.org/3/tutorial/)
- W3Schools Python Tutorial (https://www.w3schools.com/python/)
- Real Python - Beginner (https://realpython.com/start-here/)
```

---

## 🎓 **Learning Path for This Code**

1. **Start**: Understand Flask basics (routing, templates)
2. **Next**: Learn Jinja2 templating ({{ variables }}, {% if %})
3. **Then**: Understand transformers and HuggingFace models
4. **Advanced**: Fine-tune emotion model with custom training data

---

## 📚 **Additional Resources**

- **Flask Documentation**: https://flask.palletsprojects.com/
- **HuggingFace Transformers**: https://huggingface.co/transformers/
- **Emotion Model Paper**: https://arxiv.org/abs/2104.07143

---

**Built with ❤️ for students | Emotion-Aware | Multilingual | 7 Indian Languages**
