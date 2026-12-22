from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

texts = ["team won the football match", "player scored a goal",
         "new computer chip released", "robot uses artificial intelligence",
         "recipe uses fresh pasta", "chef cooks a tasty meal"]
labels = ["sports", "sports", "technology", "technology", "food", "food"]

vectorizer = TfidfVectorizer()       # rare, telling words weigh more
X = vectorizer.fit_transform(texts)
model = MultinomialNB().fit(X, labels)

for sentence in ["robot learned a task", "team scored a goal",
                 "chef made fresh pasta"]:
    print(sentence, "=>", model.predict(vectorizer.transform([sentence]))[0])
