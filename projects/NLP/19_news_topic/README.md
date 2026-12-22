# Project 19 of 25: News Topic Classifier

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Natural Language Processing** · Concept: **TF-IDF features**

How do news sites sort stories into sports, tech or food?

## How it works

We turn every headline into word scores, so rare but telling words count more. That is called T F I D F. Naive Bayes then picks the most likely topic.

## Run it

```bash
pip install -r requirements.txt
python 19_news_topic.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

```text
robot learned a task => technology
team scored a goal => sports
chef made fresh pasta => food
```

## One thing to remember

A headline that uses words the model never saw gets a guess, not an answer.

## Your challenge

Add a fourth topic, music, with two headlines, and test it.
