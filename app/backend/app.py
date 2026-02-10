import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from flask import Flask, render_template, request

# Import configuration
try:
    import config
except ImportError:
    print("⚠️  Warning: config.py not found. Make sure to create it from config.py")
    config = None

# Set up paths for templates and static files
base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
app = Flask(__name__, 
            template_folder=os.path.join(base_dir, 'templates'),
            static_folder=os.path.join(base_dir, 'static'))

# Load chatbot model once at startup
print("Loading emotion model...")
from chatbot import get_response
print("Model loaded successfully!")

@app.route("/", methods=["GET", "POST"])
def index():
    emotion = ""
    response = ""
    last_message = ""
    language = "en"
    resources = []

    if request.method == "POST":
        try:
            user_input = request.form.get("message", "")
            if user_input:
                last_message = user_input
                print(f"User input: {user_input}")
                emotion, response, language, resources = get_response(user_input)
                print(f"Emotion: {emotion}, Language: {language}, Response: {response}, Resources: {resources}")
        except Exception as e:
            import traceback
            print(f"Error processing message: {e}")
            traceback.print_exc()
            response = "Sorry, there was an error. Please try again."
            emotion = "error"

    return render_template("index.html", 
                         emotion=emotion, 
                         response=response,
                         last_message=last_message,
                         language=language,
                         resources=resources)

if __name__ == "__main__":
    # Use config if available, otherwise use defaults
    if config:
        app.run(
            host=config.FLASK_HOST,
            port=config.FLASK_PORT,
            debug=config.FLASK_DEBUG,
            threaded=config.FLASK_THREADED
        )
    else:
        app.run(host='127.0.0.1', port=5000, debug=False, threaded=True)
