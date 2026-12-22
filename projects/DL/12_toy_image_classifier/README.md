# Project 12 of 25: Toy Image Classifier

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Deep Learning** · Concept: **Synthetic images**

Can we teach a network to see without downloading a single photo?

## How it works

A small convolutional network learns that vertical and horizontal bars light up different filters. Synthetic data lets you test an idea before you collect real photos.

## Run it

```bash
pip install -r requirements.txt
python 12_toy_image_classifier.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

```text
Epoch 1: accuracy on held-out pictures 1.00
Epoch 2: accuracy on held-out pictures 1.00
Epoch 3: accuracy on held-out pictures 1.00
Epoch 4: accuracy on held-out pictures 1.00
Epoch 5: accuracy on held-out pictures 1.00
Toy pattern classifier ready; it does not recognize real pets.
```

## One thing to remember

Perfect accuracy here only means the task is easy. This model does not recognise real pets.

## Your challenge

Add a third class, a diagonal line, and retrain the network.
