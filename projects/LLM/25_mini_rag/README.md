# Project 25 of 25: Mini RAG: Ask Your Notes

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Large Language Models** · Concept: **Retrieval before answering**

How can a chatbot answer from your own notes?

## How it works

RAG means retrieval augmented generation. We find the most relevant note first, then answer using it. A full system would send that note to a language model.

## Run it

```bash
pip install -r requirements.txt
python 25_mini_rag.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

```text
Question: What are large language models?
Retrieved context: LLMs learn language patterns from large text collections.
Answer based on retrieved note: LLMs learn language patterns from large text collections.
```

## One thing to remember

If the answer is not in the notes, the bot should say so instead of guessing.

## Your challenge

Add a rule that says, I don't know, when the best score is below zero point two.
