"""
Configuration file for API keys and settings
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Google Gemini API Key (Optional - Free!)
# Get from: https://ai.google.dev/
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', None)

# Emotion Model Settings
EMOTION_MODEL = "j-hartmann/emotion-english-distilroberta-base"
MODEL_RETURN_ALL_SCORES = True

# Flask Settings
FLASK_HOST = '127.0.0.1'
FLASK_PORT = 5000
FLASK_DEBUG = False
FLASK_THREADED = True

print(f"✅ Config loaded")
print(f"   Gemini API Key: {'✓ Set' if GEMINI_API_KEY else '✗ Not set (using standard responses)'}")
print(f"   Flask: {FLASK_HOST}:{FLASK_PORT}")
print(f"   Gemini API Key: {'✓ Set' if GEMINI_API_KEY else '✗ Not set (using standard responses)'}")
print(f"   Flask: {FLASK_HOST}:{FLASK_PORT}")
