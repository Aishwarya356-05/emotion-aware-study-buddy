import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from flask import Flask, render_template, request
from chatbot import get_response
import os

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():

    emotion = "neutral"
    response = ""
    language = "en"
    resources = []
    last_message = ""

    if request.method == "POST":
        user_input = request.form.get("message", "").strip()
        last_message = user_input
        emotion, response, language, resources = get_response(user_input)

    return render_template("index.html", emotion=emotion, response=response, language=language, resources=resources, last_message=last_message)


if __name__ == "__main__":
    app.run(debug=True)
