from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

docs = ["ML models learn from training data.",
        "Neural networks contain artificial neurons.",
        "Deep learning uses multi-layer neural networks.",
        "NLP works with text and human language.",
        "LLMs learn language patterns from large text collections."]
question = "What are large language models?"

vectorizer = TfidfVectorizer()
D = vectorizer.fit_transform(docs)          # 1. index the notes
q = vectorizer.transform([question])
best = cosine_similarity(q, D).ravel().argmax()   # 2. retrieve
context = docs[best]

print("Question:", question)
print("Retrieved context:", context)
print("Answer based on retrieved note:", context)   # 3. answer from it
