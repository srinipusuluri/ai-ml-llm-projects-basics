import tensorflow as tf

# First run downloads the pre-trained weights (about 14 MB).
model = tf.keras.applications.MobileNetV2(weights="imagenet")
print("Pre-trained layers ready to reuse:", len(model.layers))

# Use a random picture only to show the pipeline works.
tf.keras.utils.set_random_seed(7)
image = tf.random.uniform((1, 224, 224, 3), maxval=255)
image = tf.keras.applications.mobilenet_v2.preprocess_input(image)
scores = model.predict(image, verbose=0)
top3 = tf.keras.applications.mobilenet_v2.decode_predictions(scores, top=3)[0]
for _, name, score in top3:
    print(f"{name}: {score:.3f}")
print("A random image has no meaningful real-world label.")
