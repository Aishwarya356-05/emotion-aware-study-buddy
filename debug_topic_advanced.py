import re
from chatbot import detect_topic, topics_resources

text = "Explain concept"
t = text.lower()

print(f"Original Text: '{text}'")
print(f"Lower Case: '{t}'")

print("Checking 'c' key in topics_resources:")
if "c" in topics_resources:
    print(f"Key 'c' exists.")
    pattern = r'\b' + re.escape("c") + r'\b'
    print(f"Pattern for 'c': '{pattern}'")
    match = re.search(pattern, t)
    print(f"Match result: {match}")
else:
    print("Key 'c' NOT found in topics_resources keys:", topics_resources.keys())

print("\nRunning detect_topic full function:")
detected = detect_topic(text)
print(f"Detected Topic: '{detected}'")

print("\nChecking all keys matches against text:")
for key in sorted(topics_resources.keys(), key=len, reverse=True):
    pattern = r'\b' + re.escape(key) + r'\b'
    match = re.search(pattern, t)
    print(f"Key: '{key}', Pattern: '{pattern}', Match: {match}")
