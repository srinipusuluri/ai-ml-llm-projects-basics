# Project 1 of 25: House Price Prediction

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.

**Goal:** predict a home's value from a few facts about its neighbourhood. Predicting a number like this is called **regression**.

## Files

| File | What it does |
|---|---|
| `01_house_price.py` | The quick starter from the portal: six example houses, size to price, one straight line. |
| `house_price_project.py` | The full video project: 2,000 practice neighbourhoods, a linear regression, then a random forest, and a demo. |
| `requirements.txt` | Libraries to install. |

## Run it

```bash
pip install -r requirements.txt
python 01_house_price.py
python house_price_project.py
```

Or paste either file into a Google Colab cell and press Run. No download is needed: the data is generated in the code.

## The data

The practice data is made up in the code with a fixed random seed, shaped like the California housing data
(median income, house age, rooms per home, home value). It levels off at high incomes, so it is a curve and not
a straight line. Never treat these prices as a real market.

## Output of `house_price_project.py`

```text
Sample rows (value_k = home value in $1,000s):
 income  house_age  rooms  value_k
   9.51         17    7.1    516.0
   5.83         43    6.0    438.0
  10.44          2    4.2    513.0
   8.67         23    6.7    505.0
   2.04         41    3.4    253.0

Average error on unseen homes:
  Linear regression: $27.2k
  Random forest:     $13.2k

Demo: change the income, keep age 20 and 5 rooms
  income $20k -> predicted value $302k
  income $40k -> predicted value $403k
  income $60k -> predicted value $459k
  income $80k -> predicted value $484k
  income $100k -> predicted value $497k
```

The random forest's error is about half the straight line's, because it can follow the curve.

## Your challenge

Add one new feature, such as rooms per person, and see if the error drops.
