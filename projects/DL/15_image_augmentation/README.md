# Project 15 of 25: Image Augmentation Playground

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Deep Learning** · Concept: **Flips, rotations and zooms**

How do you get more training pictures without taking more photos?

## How it works

Each pass through the pipeline flips, turns and zooms the picture by a random amount, so one photo becomes many slightly different training examples. This is called data augmentation.

## Run it

```bash
pip install -r requirements.txt
python 15_image_augmentation.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

```text
Version 1: shape (1, 32, 32, 1), white area 206 pixels
Version 2: shape (1, 32, 32, 1), white area 188 pixels
Version 3: shape (1, 32, 32, 1), white area 169 pixels
Original white area: 192 pixels
```

## One thing to remember

Only use changes that keep the label true. A flipped six can look like a nine.

## Your challenge

Add random contrast and compare the pixel values.
