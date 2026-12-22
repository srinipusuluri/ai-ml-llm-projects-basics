from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

notes = ["ML learns patterns from examples.",
         "Neural networks contain connected neurons.",
         "Deep learning uses many network layers.",
         "NLP works with human language.",
         "LLMs learn patterns from large text collections."]
question = "What works with human language?"

vectorizer = TfidfVectorizer()
matrix = vectorizer.fit_transform(notes + [question])
scores = cosine_similarity(matrix[-1], matrix[:-1]).ravel()  # 0..1

print("Question:", question)
for note, score in sorted(zip(notes, scores), key=lambda p: -p[1])[:3]:
    print(f"  {score:.2f}  {note}")
print("Best matching note:", notes[scores.argmax()])
