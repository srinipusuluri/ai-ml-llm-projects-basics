# Project 8 of 25: Solve XOR with a Neural Network

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Neural Networks** · Concept: **Backpropagation**

Why does a neural network need hidden layers?

## How it works

No single straight line can separate these answers, so we add a hidden layer of four neurons. Backpropagation sends the error backwards and adjusts every weight a little.

## Run it

```bash
pip install -r requirements.txt
python 08_xor_network.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

```text
Inputs: [[0, 0], [0, 1], [1, 0], [1, 1]]
XOR predictions: [0.01 0.98 0.98 0.03]
```

## One thing to remember

Training starts from random weights, so a different seed can get stuck. Try a few.

## Your challenge

Change the hidden layer from four neurons to two, and see if it still learns.
