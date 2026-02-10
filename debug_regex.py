import re

text = "ಹಾಯ್"
pattern = r'\bಹಾಯ್\b'

print(f"Text: '{text}'")
print(f"Pattern: '{pattern}'")
match = re.search(pattern, text)
print(f"Match with \\b: {match}")

# Try with whitespace boundaries
pattern2 = r'(?:^|\s)ಹಾಯ್(?:\s|$)'
match2 = re.search(pattern2, text)
print(f"Match with space/start/end: {match2}")
