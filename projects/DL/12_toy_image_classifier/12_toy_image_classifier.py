import numpy as np, tensorflow as tf

tf.keras.utils.set_random_seed(3)
rng = np.random.default_rng(3)
images, labels = [], []
for _ in range(300):                     # make 300 tiny 8x8 pictures
    im = rng.random((8, 8, 1)) * 0.1     # faint noise
    if rng.random() < 0.5:
        im[:, 3:5, :] += 0.8; labels.append(0)   # vertical bar
    else:
        im[3:5, :, :] += 0.8; labels.append(1)   # horizontal bar
    images.append(im)
X = np.clip(np.array(images), 0, 1).astype("float32"); y = np.array(labels)

model = tf.keras.Sequential([
    tf.keras.layers.Input((8, 8, 1)),
    tf.keras.layers.Conv2D(8, 3, activation="relu"),
    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(2, activation="softmax")])
model.compile("adam", "sparse_categorical_crossentropy", metrics=["accuracy"])
h = model.fit(X, y, epochs=5, validation_split=0.2, verbose=0)
for i, acc in enumerate(h.history["val_accuracy"], 1):
    print(f"Epoch {i}: accuracy on held-out pictures {acc:.2f}")
print("Toy pattern classifier ready; it does not recognize real pets.")
