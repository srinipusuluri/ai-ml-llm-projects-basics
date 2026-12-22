# Project 9 of 25: Handwritten Digit MLP

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Neural Networks** · Concept: **Dense neural network**

How does a machine read a number you scribbled by hand?

## How it works

Each picture becomes a row of sixty four numbers. A multi-layer perceptron connects them all to thirty two hidden neurons, which then vote for one of ten digits.

## Run it

```bash
pip install -r requirements.txt
python 09_digit_mlp.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

```text
Test accuracy: 97.3 %
First 10 guesses: [4, 7, 9, 6, 6, 6, 6, 6, 1, 1]
Real answers:     [4, 7, 9, 6, 6, 6, 6, 6, 1, 1]
```

## One thing to remember

Your handwriting may look different from the training pictures, so centre and resize it first.

## Your challenge

Try sixty four hidden neurons, then eight, and compare the accuracy.
