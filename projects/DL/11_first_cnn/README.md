# Project 11 of 25: First CNN: Digit Recognition

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Deep Learning** · Concept: **Convolution layers**

How can a network find the strokes that make up a digit?

## How it works

A convolutional network slides tiny three by three filters over the picture to find edges and strokes, then a final layer picks the digit.

## Run it

```bash
pip install -r requirements.txt
python 11_first_cnn.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

```text
Epoch 1: training accuracy 0.40
Epoch 2: training accuracy 0.79
Epoch 3: training accuracy 0.88
Epoch 4: training accuracy 0.91
Epoch 5: training accuracy 0.92
Epoch 6: training accuracy 0.93
Test accuracy: 92.5 %
```

## One thing to remember

More training rounds are not always better. Watch the test score, not just the training score.

## Your challenge

Add a second convolution layer and see if the test accuracy improves.
