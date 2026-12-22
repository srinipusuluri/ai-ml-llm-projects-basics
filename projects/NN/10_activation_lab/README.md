# Project 10 of 25: Activation Function Lab

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Neural Networks** · Concept: **ReLU, sigmoid and tanh**

What is the small function that decides what a neuron passes on?

## How it works

ReLU keeps positive numbers and turns negatives into zero. Sigmoid squashes everything between zero and one, and tanh between minus one and one.

## Run it

```bash
pip install -r requirements.txt
python 10_activation_lab.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

```text
Input:   [-3. -1.  0.  1.  3.]
ReLU:    [0. 0. 0. 1. 3.]
Sigmoid: [0.047 0.269 0.5   0.731 0.953]
Tanh:    [-0.995 -0.762  0.     0.762  0.995]
```

## One thing to remember

Sigmoid and tanh go flat for big inputs, which can slow down learning in deep networks.

## Your challenge

Add Leaky ReLU, which lets a little of the negative side through.
