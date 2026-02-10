from chatbot import detect_intent, detect_language

text = "ಹಾಯ್"  # Kannada for "Hi"

print(f"Text: '{text}'", flush=True)
print(f"Detected Language: {detect_language(text)}", flush=True)
print(f"Detected Intent: {detect_intent(text)}", flush=True)

# Expected: intent='greeting'
# Actual: intent='default' (because keyword is missing)
