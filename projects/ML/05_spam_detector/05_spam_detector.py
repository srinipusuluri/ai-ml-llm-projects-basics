from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

messages = ["win a free prize", "claim cash reward", "click this offer",
            "hello see you today", "send homework please",
            "meeting starts soon"]
labels = ["spam", "spam", "spam", "normal", "normal", "normal"]

vectorizer = CountVectorizer()             # words -> counts
X = vectorizer.fit_transform(messages)
model = MultinomialNB().fit(X, labels)     # Naive Bayes

for new in ["claim your free reward", "see you at the meeting"]:
    print(new, "=>", model.predict(vectorizer.transform([new]))[0])
