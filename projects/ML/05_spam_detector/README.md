# Project 5 of 25: Tiny Spam Detector

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Machine Learning** · Concept: **Text classification**

How does your inbox know that a free prize message is a trick?

## How it works

We turn every message into word counts. Naive Bayes then asks which label those words make most likely.

## Run it

```bash
pip install -r requirements.txt
python 05_spam_detector.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

```text
claim your free reward => spam
see you at the meeting => normal
```

## One thing to remember

Blocking a genuine message is worse than missing one spam, so watch false alarms.

## Your challenge

Try to write a spam message that fools your own model, then fix it.
