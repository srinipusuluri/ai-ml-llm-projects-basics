import re
from collections import Counter

text = ("Machine learning lets computers learn from examples. "
        "A model studies data and finds patterns. "
        "Training means showing examples to a model. "
        "After training, a model can make predictions. "
        "Testing checks predictions on new examples.")

sentences = re.split(r"(?<=[.!?])\s+", text)
counts = Counter(re.findall(r"[a-z]+", text.lower()))   # word frequency

def score(s):   # a sentence full of common words scores high
    return sum(counts[w] for w in re.findall(r"[a-z]+", s.lower()))

print("Summary:")
for sentence in sorted(sentences, key=score, reverse=True)[:2]:
    print("-", sentence)
