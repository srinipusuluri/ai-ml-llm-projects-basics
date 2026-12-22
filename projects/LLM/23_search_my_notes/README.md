# Project 23 of 25: Ask Questions About Your Text

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Large Language Models** · Concept: **Similarity search**

How can a program find the note that answers your question?

## How it works

We turn the question and every note into word scores, then measure how closely they point the same way. This is called cosine similarity, and finding the right passage is the first step toward RAG.

## Run it

```bash
pip install -r requirements.txt
python 23_search_my_notes.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

```text
Question: What works with human language?
  0.73  NLP works with human language.
  0.00  ML learns patterns from examples.
  0.00  Neural networks contain connected neurons.
Best matching note: NLP works with human language.
```

## One thing to remember

Word matching misses meaning. A question that uses different words for the same idea scores zero.

## Your challenge

Ask five different questions and check if the best note makes sense each time.
