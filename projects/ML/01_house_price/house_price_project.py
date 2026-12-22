"""Project 1 of 25: House Price Prediction (AI & Quantum Simplified).
Synthetic neighbourhood data shaped like the California housing data (no download needed).
Run: python house_price_project.py
"""
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

rng = np.random.default_rng(42)
n = 2000
income = rng.uniform(1, 12, n)        # median income, in $10,000s
age = rng.integers(1, 52, n)          # median house age, in years
rooms = rng.uniform(3, 8, n)          # average rooms per home
# Made-up rule plus noise: value grows with income and rooms, falls a little with age,
# and levels off at high incomes (a curve, not a straight line).
value = 40 + 420 * (1 - np.exp(-income / 3)) + 15 * rooms - 1.0 * age + rng.normal(0, 15, n)
data = pd.DataFrame({"income": income.round(2), "house_age": age, "rooms": rooms.round(1), "value_k": value.round(0)})
print("Sample rows (value_k = home value in $1,000s):")
print(data.head(5).to_string(index=False))

X = data[["income", "house_age", "rooms"]]   # inputs
y = data["value_k"]                           # the answer to predict
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)     # 80% train, 20% test

line = LinearRegression().fit(X_train, y_train)
forest = RandomForestRegressor(n_estimators=200, random_state=42)
forest.fit(X_train, y_train)

err_line = mean_absolute_error(y_test, line.predict(X_test))
err_forest = mean_absolute_error(y_test, forest.predict(X_test))
print("\nAverage error on unseen homes:")
print(f"  Linear regression: ${err_line:.1f}k")
print(f"  Random forest:     ${err_forest:.1f}k")

print("\nDemo: change the income, keep age 20 and 5 rooms")
for inc in [2, 4, 6, 8, 10]:
    home = pd.DataFrame({"income": [inc], "house_age": [20], "rooms": [5.0]})
    print(f"  income ${inc * 10}k -> predicted value ${forest.predict(home)[0]:.0f}k")
