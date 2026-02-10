import re

text = "ಹಾಯ್"
text_lower = text.lower()
keyword = "ಹಾಯ್"
patterns = [keyword]

print(f"Original: '{text}'")
print(f"Lower: '{text_lower}'")
print(f"Keyword: '{keyword}'")
print(f"Keyword in Lower: {keyword in text_lower}")

pattern = r'(?:^|\s)(' + '|'.join(map(re.escape, patterns)) + r')(?:$|\s|[.,!?])'
print(f"Pattern: {pattern}")
match = re.search(pattern, text_lower)
print(f"Match: {match}")

# Test simple match
print(f"Direct Match: {re.search(keyword, text_lower)}")
