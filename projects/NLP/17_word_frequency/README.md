# Project 17 of 25: Word Frequency Counter

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Natural Language Processing** · Concept: **Counting words**

Which words matter most in a paragraph?

## How it works

We pull out every word, drop common filler words called stop words, and count what is left.

## Run it

```bash
python 17_word_frequency.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

```text
machine    ## 2
learning   ## 2
helps      ## 2
learns     # 1
examples   # 1
nlp        # 1
computers  # 1
work       # 1
```

## One thing to remember

Counting ignores meaning and order. Learns and learning are counted as different words.

## Your challenge

Paste in a news article and find its top ten words.
