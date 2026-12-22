import tensorflow as tf
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

tf.keras.utils.set_random_seed(42)       # same result every run
d = load_digits()                        # 1,797 digit pictures, 8x8
X = d.images.astype("float32")[..., None] / 16
X_train, X_test, y_train, y_test = train_test_split(
    X, d.target, test_size=0.2, random_state=42, stratify=d.target)

model = tf.keras.Sequential([
    tf.keras.layers.Input((8, 8, 1)),
    tf.keras.layers.Conv2D(8, 3, activation="relu"),  # 8 small filters
    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(10, activation="softmax")])  # 10 digits
model.compile(optimizer="adam", loss="sparse_categorical_crossentropy",
              metrics=["accuracy"])
history = model.fit(X_train, y_train, epochs=6, verbose=0)
for i, acc in enumerate(history.history["accuracy"], 1):
    print(f"Epoch {i}: training accuracy {acc:.2f}")
loss, acc = model.evaluate(X_test, y_test, verbose=0)
print(f"Test accuracy: {acc * 100:.1f} %")
