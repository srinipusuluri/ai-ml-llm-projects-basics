from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score

data = load_digits()            # 1,797 pictures, 8x8 pixels each
X = data.data / 16              # pixel values 0..16 -> 0..1
y = data.target
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=1, stratify=y)

model = MLPClassifier(hidden_layer_sizes=(32,), max_iter=500,
                      random_state=1)   # one hidden layer, 32 neurons
model.fit(X_train, y_train)
print("Test accuracy:", round(accuracy_score(y_test, model.predict(X_test)) * 100, 1), "%")
print("First 10 guesses:", model.predict(X_test[:10]).tolist())
print("Real answers:    ", y_test[:10].tolist())
