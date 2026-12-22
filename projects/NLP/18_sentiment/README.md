# Project 18 of 25: Positive or Negative Sentiment

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Natural Language Processing** · Concept: **Sentiment analysis**

Can a computer tell if a review is happy or upset?

## How it works

The model learns which words appear with each label, like wonderful with positive and dull with negative. Finding the mood of text is called sentiment analysis.

## Run it

```bash
pip install -r requirements.txt
python 18_sentiment.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

```text
great and wonderful film => positive
a dull and boring story => negative
```

## One thing to remember

Sarcasm still confuses models. Saying great, another delay, is not praise.

## Your challenge

Collect ten tricky sentences, like not bad, and see how many the model gets right.
