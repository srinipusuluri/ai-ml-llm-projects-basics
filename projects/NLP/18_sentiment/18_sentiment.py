from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

texts = ["wonderful fun movie", "loved the great story",
         "happy excellent film", "boring dull movie",
         "hated the story", "terrible bad film"]
labels = ["positive", "positive", "positive",
          "negative", "negative", "negative"]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)
model = MultinomialNB().fit(X, labels)

for review in ["great and wonderful film", "a dull and boring story"]:
    print(review, "=>", model.predict(vectorizer.transform([review]))[0])
