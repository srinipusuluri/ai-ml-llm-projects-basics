import re
from collections import Counter

paragraph = ("Machine learning learns from examples. NLP helps computers "
             "work with human language. Python helps us explore machine "
             "learning.")
stop = {"the", "from", "with", "and", "us"}   # common filler words

words = [w for w in re.findall(r"[a-z]+", paragraph.lower())
         if w not in stop]
for word, count in Counter(words).most_common(8):
    print(f"{word:<10} {'#' * count} {count}")
