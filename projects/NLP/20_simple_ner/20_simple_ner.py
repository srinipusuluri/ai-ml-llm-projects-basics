import re

sentence = "Maya visited Dallas on 12/05/2026 and met Alex."

# Rule 1: a capital letter followed by small letters
names = re.findall(r"\b[A-Z][a-z]+\b", sentence)
# Rule 2: day/month/year written with slashes
dates = re.findall(r"\b\d{1,2}/\d{1,2}/\d{4}\b", sentence)

print("Possible names or places:", names)
print("Date patterns:", dates)
print("A full NER model uses context; these are only simple rules.")
