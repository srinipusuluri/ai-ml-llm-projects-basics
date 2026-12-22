import numpy as np
import tensorflow as tf
from sklearn.datasets import load_digits

tf.keras.utils.set_random_seed(4)
clean = load_digits().images.astype("float32")[..., None] / 16
rng = np.random.default_rng(4)
noisy = np.clip(clean + rng.normal(0, 0.2, clean.shape), 0, 1)  # add static

model = tf.keras.Sequential([
    tf.keras.layers.Input((8, 8, 1)),
    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(32, activation="relu"),     # squeeze 64 -> 32
    tf.keras.layers.Dense(64, activation="sigmoid"),  # rebuild 32 -> 64
    tf.keras.layers.Reshape((8, 8, 1))])
model.compile(optimizer="adam", loss="mse")
model.fit(noisy, clean, epochs=60, verbose=0)   # noisy in, clean out

rebuilt = model.predict(noisy, verbose=0)
print("Error before cleaning:", round(float(np.mean((noisy - clean) ** 2)), 4))
print("Error after cleaning: ", round(float(np.mean((rebuilt - clean) ** 2)), 4))
print("Rebuilt image shape:", rebuilt[:1].shape)
