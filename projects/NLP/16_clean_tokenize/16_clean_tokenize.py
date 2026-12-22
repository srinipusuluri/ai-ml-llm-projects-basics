import re

sentence = "Hello Students! Welcome to AI Sunday. Let's learn NLP."

lower = sentence.lower()                      # 1. lowercase
clean = re.sub(r"[^a-zA-Z\s']", "", lower)    # 2. drop punctuation
tokens = clean.split()                        # 3. split into words

print("Original:", sentence)
print("Cleaned: ", clean)
print("Tokens:  ", tokens)
print("Token count:", len(tokens))
