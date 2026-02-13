# Regular expressions are used to search, match, and manipulate patterns in text.

import re

text = "My phone number is 9876543210"

# Find digits
result = re.findall(r"\d+", text)

print(result)
