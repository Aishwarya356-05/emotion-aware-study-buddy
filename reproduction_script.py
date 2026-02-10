from chatbot import detect_intent, detect_topic

text = "i want help in getting the notes for machine learning"

print(f"Text: '{text}'")
print(f"Detected Intent: {detect_intent(text)}")
print(f"Detected Topic: {detect_topic(text)}")

# Expected: intent='help', topic='machine learning'
# Actual (Hypothesis): intent='greeting' (due to 'hi' in 'machine'), topic='c' (due to 'c' in 'machine')
