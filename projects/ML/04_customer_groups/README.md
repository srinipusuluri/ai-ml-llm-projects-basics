# Project 4 of 25: Customer Groups with K-Means

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Machine Learning** · Concept: **Unsupervised clustering**

Not every shopper is the same, so how do stores find their groups?

## How it works

There are no correct answers here. K-means places three centre points and keeps moving them until each shopper sits with the closest centre. This is unsupervised learning.

## Run it

```bash
pip install -r requirements.txt
python 04_customer_groups.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

```text
[ 1 20] belongs to group 0
[ 2 25] belongs to group 0
[ 2 35] belongs to group 0
[  8 180] belongs to group 1
[  9 200] belongs to group 1
[ 10 210] belongs to group 1
[ 4 90] belongs to group 2
[  5 100] belongs to group 2
[  6 110] belongs to group 2
```

## One thing to remember

The model finds groups, but people give them names, and names can mislead.

## Your challenge

Write a different offer for each group.
