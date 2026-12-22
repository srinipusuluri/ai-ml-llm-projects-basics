# Project 7 of 25: Perceptron AND Gate

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Neural Networks** · Concept: **Learning from mistakes**

Can a tiny program learn a rule just by fixing its own mistakes?

## How it works

A perceptron multiplies each input by a weight, adds a bias, and answers one if the total is above zero. When a guess is wrong, it nudges the weights toward the right answer.

## Run it

```bash
python 07_perceptron_and.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

```text
Learned weights: 0.2 0.1 bias -0.2
0 AND 0 = 0
0 AND 1 = 0
1 AND 0 = 0
1 AND 1 = 1
```

## One thing to remember

One perceptron can only draw a single straight line, so some rules, like X O R, are out of its reach.

## Your challenge

Change the answers to the OR rule and see if it learns that too.
