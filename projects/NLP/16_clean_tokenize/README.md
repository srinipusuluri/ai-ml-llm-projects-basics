# Project 16 of 25: Clean and Tokenize Text

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Natural Language Processing** · Concept: **Text preparation**

Before a computer can read a sentence, what does it have to do first?

## How it works

We lowercase everything, remove punctuation, and split the sentence into words. Each word is called a token.

## Run it

```bash
python 16_clean_tokenize.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

```text
Original: Hello Students! Welcome to AI Sunday. Let's learn NLP.
Cleaned:  hello students welcome to ai sunday let's learn nlp
Tokens:   ['hello', 'students', 'welcome', 'to', 'ai', 'sunday', "let's", 'learn', 'nlp']
Token count: 9
```

## One thing to remember

Cleaning can remove meaning. U S and us become the same word once capitals are gone.

## Your challenge

Remove common words like to and let's, and print the shorter list.
