# Project 13 of 25: Transfer Learning Demo

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Deep Learning** · Concept: **Pre-trained models**

Why train from zero when a network already knows shapes and textures?

## How it works

Instead of starting from zero, we load a network that already learned shapes and textures. Reusing it for a new job is called transfer learning.

## Run it

```bash
pip install -r requirements.txt
python 13_transfer_learning.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

```text

Pre-trained layers ready to reuse: 156

velvet: 0.356
bubble: 0.221
wool: 0.065
A random image has no meaningful real-world label.
```

## One thing to remember

A picture outside what the model knows still gets a confident-sounding label. Random noise has no real label.

## Your challenge

Load a real photo of your own with Keras image tools and see the top three guesses.
