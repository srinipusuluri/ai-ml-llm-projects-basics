# Project 24 of 25: Simple Text Summarizer

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Large Language Models** · Concept: **Extractive summary**

No time to read it all? Can a program pick the key sentences for you?

## How it works

We count how often every word appears, then give each sentence the total of its word counts. The highest scoring sentences become the summary. This is called an extractive summary.

## Run it

```bash
python 24_simple_summarizer.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

```text
Summary:
- Training means showing examples to a model.
- After training, a model can make predictions.
```

## One thing to remember

Long sentences score high just because they have more words, and the summary can lose the main idea.

## Your challenge

Divide each score by the sentence length and see if the summary changes.
