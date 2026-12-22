import numpy as np
import tensorflow as tf

tf.keras.utils.set_random_seed(15)
picture = np.zeros((1, 32, 32, 1), dtype="float32")
picture[:, 8:24, 10:22, :] = 1          # a white rectangle

augment = tf.keras.Sequential([
    tf.keras.layers.RandomFlip("horizontal"),
    tf.keras.layers.RandomRotation(0.15),   # turn up to about 27 degrees
    tf.keras.layers.RandomZoom(0.15)])
for i in range(3):
    new_picture = augment(picture, training=True).numpy()
    print(f"Version {i + 1}: shape {new_picture.shape},",
          f"white area {new_picture.sum():.0f} pixels")
print("Original white area:", int(picture.sum()), "pixels")
