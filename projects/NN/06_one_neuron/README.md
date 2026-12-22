# Project 6 of 25: Meet One Neuron

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Neural Networks** · Concept: **Weighted sum + sigmoid**

What does a single artificial neuron actually calculate?

## How it works

Each input is multiplied by its weight, the results are added, and the bias is added on top. A sigmoid then squashes that total into a number between zero and one.

## Run it

```bash
python 06_one_neuron.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

```text
Weighted sum: 0.31
Neuron output: 0.577
```

## One thing to remember

These weights are chosen by hand. A real network learns its weights from data.

## Your challenge

Make the third weight positive and predict, before you run it, whether the output goes up.
