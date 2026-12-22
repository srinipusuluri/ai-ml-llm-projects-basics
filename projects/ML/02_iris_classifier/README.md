# Project 2 of 25: Iris Flower Classifier

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Machine Learning** · Concept: **Classification**

Can a computer name a flower just from a few measurements?

## How it works

A decision tree asks questions like, is the petal shorter than two and a half centimetres? Each answer leads to the next question, until it reaches a flower type. Picking a label like this is called classification.

## Run it

```bash
pip install -r requirements.txt
python 02_iris_classifier.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

```text
Test accuracy: 100.0 %
Sample flower: setosa
```

## One thing to remember

One hundred percent on a tiny test set is not proof of a perfect model. Try other random splits before you trust it.

## Your challenge

Change max depth to one, then to five, and see how the accuracy changes.
