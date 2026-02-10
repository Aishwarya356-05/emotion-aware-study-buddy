from chatbot import detect_intent, detect_language

text = "ಹಾಯ್"  # Kannada for "Hi"

with open("output_kan.txt", "w", encoding="utf-8") as f:
    f.write(f"Text: '{text}'\n")
    f.write(f"Detected Language: {detect_language(text)}\n")
    f.write(f"Detected Intent: {detect_intent(text)}\n")

# Expected: intent='greeting'
