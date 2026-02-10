from flask import Flask, render_template, request, jsonify
import os
import google.generativeai as genai
from dotenv import load_dotenv   # 👈 ADD THIS

load_dotenv()  # 👈 ADD THIS (loads .env file)

# ---------------- CONFIG ----------------
GENAI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GENAI_API_KEY:
    raise RuntimeError("❌ GEMINI_API_KEY not found. Check your .env file")

genai.configure(api_key=GENAI_API_KEY)
model = genai.GenerativeModel("gemini-pro")

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"reply": "Please enter a message."})

    try:
        response = model.generate_content(message)
        reply = response.text
    except Exception as e:
        reply = f"Error: {e}"

    return jsonify({"reply": reply})

if __name__ == "__main__":
    print("✅ Study Buddy running at http://127.0.0.1:5000")
    app.run(debug=True)
