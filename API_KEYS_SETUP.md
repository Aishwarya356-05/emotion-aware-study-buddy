# 🔑 API Keys Setup Guide

## Quick Summary

Your chatbot **works without any API keys**. But you can optionally add **Google Gemini API key** for **AI-powered enhanced responses** (completely FREE!).

---

## 🚀 **Option 1: Without API Key (Default - Works Great!)**

Just run the app as-is:

```bash
C:/Users/aishw/OneDrive/Desktop/chatbot/.venv/Scripts/python.exe app/backend/app.py
```

**Features**:
- ✅ Full emotion detection works
- ✅ Multi-language support (7 Indian languages)
- ✅ Intent-based responses
- ✅ Resource linking
- ✅ Fast startup (no external API calls)
- ⚠️ Limited to predefined responses (no AI enhancement)

**Perfect for**:
- 🚀 Quick start
- 📚 Local development
- 🎓 Learning purposes

---

## 🤖 **Option 2: Add Gemini API Key (AI-Powered Responses) - FREE!**

Google's Gemini API gives you **FREE credits** for development!

### **Step 1: Get Your Gemini API Key**

1. Go to: https://ai.google.dev/
2. Click **"Get started in Google AI Studio"**
3. Sign in with your Google account (creates free tier automatically)
4. Click **"Create API key"**
5. Copy your API key

**No credit card required!** 🎉

### **Step 2: Create `.env` File**

In `C:\Users\aishw\OneDrive\Desktop\chatbot\`, create `.env`:

```
GEMINI_API_KEY=AIzaSyDxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

### **Step 3: Restart the App**

```bash
C:/Users/aishw/OneDrive/Desktop/chatbot/.venv/Scripts/python.exe app/backend/app.py
```

You'll see console message:
```
✓ Gemini API initialized - Using AI-powered responses!
```

### **What You Get with Gemini**:
- 🤖 AI-powered personalized responses
- 💡 Better explanations for confusing topics
- 📚 Adaptive learning suggestions
- ✨ More natural, context-aware replies
- 🎯 Personalized study recommendations

### **Free Tier Limits**:
- ✅ 60 requests/minute (plenty for learning)
- ✅ Completely free (no credit card)
- ✅ Great for development & personal use

---

## 📁 **File Structure**

```
chatbot/
├── config.py              ← Configuration (loads .env)
├── .env                   ← Your API keys (CREATE THIS)
├── .env.example           ← Template (reference only)
├── app/
│   └── backend/
│       └── app.py         ← Uses config
├── chatbot/
│   └── __init__.py        ← Uses Gemini if available
└── ... other files
```

---

## ⚙️ **How It Works**

### **Standard Mode (No API Key)**
```
User Message → Emotion Detection → Intent Detection → Predefined Response
```

### **With Gemini (AI-Powered)**
```
User Message → Emotion Detection → Intent Detection → Gemini AI → Enhanced Response
```

If Gemini fails or is not configured, automatically falls back to standard response (no errors).

---

## ✅ **Complete Setup Steps**

### **Step 1: Create `.env` File**

In `C:\Users\aishw\OneDrive\Desktop\chatbot\`, create `.env`:

```powershell
# Windows PowerShell
@"
GEMINI_API_KEY=
"@ | Out-File .env -Encoding UTF8
```

### **Step 2: Add Your API Key**

Edit `.env` and paste your key:

```
GEMINI_API_KEY=AIzaSy_your_token_here
```

### **Step 3: Restart the App**

```bash
C:/Users/aishw/OneDrive/Desktop/chatbot/.venv/Scripts/python.exe app/backend/app.py
```

You'll see:
```
✓ Gemini API initialized - Using AI-powered responses!
```

---

## 🔒 **Security Best Practices**

### **DO:**
✅ Keep keys in `.env` file  
✅ Add `.env` to `.gitignore` (if using Git)  
✅ Regenerate keys if leaked  
✅ Never commit `.env` to GitHub  

### **DON'T:**
❌ Share `.env` file  
❌ Put keys in code  
❌ Commit `.env` to Git  

### **Protect Your `.env` File**

Create `.gitignore`:

```
.env
.env.local
__pycache__/
.venv/
*.pyc
```

---

## 🚨 **Troubleshooting**

| Issue | Solution |
|-------|----------|
| `FileNotFoundError: .env` | Create `.env` file in chatbot folder |
| Gemini not working | Check API key format (starts with `AIzaSy`) |
| Token not recognized | Verify `.env` is in correct folder |
| Rate limits exceeded | Free tier gives 60 requests/min (usually enough) |
| Responses still standard | Check console for Gemini status message |

---

## 📊 **Comparison: With vs Without**

| Feature | Without Gemini | With Gemini |
|---------|----------------|-----------|
| **Emotion Detection** | ✅ | ✅ |
| **Multi-Language** | ✅ | ✅ |
| **AI Responses** | ❌ | ✅ |
| **Rate Limit** | Unlimited | 60/min |
| **Setup Time** | 0 min | 5 min |
| **Cost** | Free | Free |
| **Startup Speed** | Fast | Fast |

---

## 💡 **Recommendations**

### **Option A: Quick Start (Recommended)**
- Skip API key
- Run immediately
- Add Gemini later if needed

### **Option B: Full Experience**
1. Get Gemini key (5 minutes, completely free)
2. Add to `.env`
3. Enjoy AI-powered responses

---

## 🤔 **Common Questions**

| Q | A |
|---|---|
| **Is Gemini free?** | Yes! Free tier gives you 60 requests/min |
| **Do I need credit card?** | No, completely free |
| **What if I lose my key?** | Regenerate from Google AI Studio |
| **Do keys expire?** | No, they're permanent until revoked |
| **Can I use multiple Gemini keys?** | Yes, create multiple keys for different projects |
| **What happens without key?** | App still works perfectly, just no AI enhancement |
| **Is my data private?** | Yes, only passed to Google for processing |

---

## 🎯 **Next Steps**

1. ✅ App works now without any setup
2. 🤖 Want AI responses? Add Gemini key (5 minutes)

**Happy studying! 📚**

Google's Gemini API gives you **FREE credits** for development!

### **Step 1: Get Your Gemini API Key**

1. Go to: https://ai.google.dev/
2. Click **"Get started in Google AI Studio"**
3. Sign in with your Google account (creates free tier automatically)
4. Click **"Create API key"**
5. Copy your API key

**No credit card required!** 🎉

### **Step 2: Add to `.env` File**

Create/Edit `.env` in `C:\Users\aishw\OneDrive\Desktop\chatbot\`:

```
HUGGINGFACE_TOKEN=hf_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
GEMINI_API_KEY=AIzaSyDxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

### **What You Get with Gemini**:
- 🤖 AI-powered personalized responses
- 💡 Better explanations for confusing topics
- 📚 Adaptive learning suggestions
- ✨ More natural, context-aware replies
- 🎯 Personalized study recommendations

### **Free Tier Limits**:
- ✅ 60 requests/minute (plenty for learning)
- ✅ Completely free (no credit card)
- ✅ Great for development & personal use

---

## 📁 **File Structure After Setup**

```
chatbot/
├── config.py              ← Configuration (loads .env)
├── .env                   ← Your API keys (CREATE THIS)
├── .env.example           ← Template (reference only)
├── app/
│   └── backend/
│       └── app.py         ← Uses config
├── chatbot/
│   └── __init__.py        ← Uses Gemini if available
└── ... other files
```

---

## ⚙️ **How It Works**

### **Standard Mode (No API Keys)**
```
User Message → Emotion Detection → Intent Detection → Predefined Response
```

### **With Gemini (AI-Powered)**
```
User Message → Emotion Detection → Intent Detection → Gemini AI → Enhanced Response
```

If Gemini fails or is not configured, automatically falls back to standard response (no errors).

---

## ✅ **Complete Setup Steps**

### **Step 1: Create `.env` File**

In `C:\Users\aishw\OneDrive\Desktop\chatbot\`, create `.env`:

```powershell
# Windows PowerShell
@"
HUGGINGFACE_TOKEN=
GEMINI_API_KEY=
"@ | Out-File .env -Encoding UTF8
```

### **Step 2: Add Your API Keys**

Edit `.env` and paste your keys:

```
HUGGINGFACE_TOKEN=hf_your_token_here
GEMINI_API_KEY=AIzaSy_your_token_here
```

### **Step 3: Restart the App**

```bash
C:/Users/aishw/OneDrive/Desktop/chatbot/.venv/Scripts/python.exe app/backend/app.py
```

You'll see console messages showing which APIs are enabled:
```
✓ Using HuggingFace authenticated mode (5000 requests/hour)
✓ Gemini API initialized - Using AI-powered responses!
```

---

## 🔒 **Security Best Practices**

### **DO:**
✅ Keep keys in `.env` file  
✅ Add `.env` to `.gitignore` (if using Git)  
✅ Use **read-only** tokens  
✅ Regenerate keys if leaked  
✅ Never commit `.env` to GitHub  

### **DON'T:**
❌ Share `.env` file  
❌ Put keys in code  
❌ Use admin/write tokens  
❌ Commit `.env` to Git  

### **Protect Your `.env` File**

Create `.gitignore`:

```
.env
.env.local
__pycache__/
.venv/
*.pyc
```

---

## 🚨 **Troubleshooting**

| Issue | Solution |
|-------|----------|
| `FileNotFoundError: .env` | Create `.env` file in chatbot folder |
| Gemini not working | Check API key format (starts with `AIzaSy`) |
| Token not recognized | Verify `.env` is in correct folder |
| Rate limits exceeded | Add official API keys (free tier sufficient) |
| Responses still standard | Check console for Gemini status message |

---

## 📊 **Comparison: With vs Without**

| Feature | No Keys | + HF Token | + Gemini | + Both |
|---------|---------|-----------|---------|---------|
| **Emotion Detection** | ✅ | ✅ | ✅ | ✅ |
| **Multi-Language** | ✅ | ✅ | ✅ | ✅ |
| **AI Responses** | ❌ | ❌ | ✅ | ✅ |
| **Fast Downloads** | ❌ | ✅ | ✅ | ✅ |
| **Rate Limit** | 100/hr | 5000/hr | 60/min | 60/min |
| **Setup Time** | 0 min | 5 min | 5 min | 10 min |
| **Cost** | Free | Free | Free | Free |

---

## 💡 **Recommendations**

### **Option A: Quick Start (Recommended)**
- Skip API keys
- Run immediately
- Add Gemini later if needed

### **Option B: Full Experience**
1. Get Gemini key (5 minutes, completely free)
2. Add to `.env`
3. Enjoy AI-powered responses

### **Option C: Production Ready**
1. Add both HuggingFace + Gemini
2. Better performance & features
3. All upgrades are free

---

## 🤔 **Common Questions**

| Q | A |
|---|---|
| **Is Gemini free?** | Yes! Free tier gives you 60 requests/min |
| **Do I need credit card?** | No, completely free |
| **Can I use both keys?** | Yes, they work together! |
| **What if I lose my key?** | Regenerate from Google AI Studio |
| **Do keys expire?** | No, they're permanent until revoked |
| **Can I use multiple Gemini keys?** | Yes, create multiple keys for different projects |
| **What happens without keys?** | App still works perfectly, just no AI enhancement |
| **Is my data private?** | Yes, only passed to Google for processing |

---

## 🎯 **Next Steps**

1. ✅ App works now without any setup
2. 🚀 Want faster downloads? Add HuggingFace token
3. 🤖 Want AI responses? Add Gemini key
4. 📈 Want both? Add both keys!

**Happy studying! 📚**
