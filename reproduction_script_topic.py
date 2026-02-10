from chatbot import detect_topic

text = "Explain concept"
detected = detect_topic(text)
print(f"Text: '{text}'")
print(f"Detected Topic: '{detected}'")

# Expected: None (or maybe 'concept' if that was a topic, but definitely not 'c')
# Actual: 'c' (Hypothesis)
