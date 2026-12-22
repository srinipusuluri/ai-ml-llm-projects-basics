# Project 20 of 25: Find Names, Places and Dates

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Natural Language Processing** · Concept: **Named entity recognition**

How can a computer pick out names, places and dates from a sentence?

## How it works

We use two simple rules: a word that starts with a capital letter, and a number pattern like a date. Finding names, places and dates is called named entity recognition.

## Run it

```bash
python 20_simple_ner.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

```text
Possible names or places: ['Maya', 'Dallas', 'Alex']
Date patterns: ['12/05/2026']
A full NER model uses context; these are only simple rules.
```

## One thing to remember

Rules break easily. The first word of every sentence is capitalised, and dates come in many formats.

## Your challenge

Add a rule for dates written like December 5, 2026.
