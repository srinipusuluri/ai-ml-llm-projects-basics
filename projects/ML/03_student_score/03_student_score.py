import numpy as np
from sklearn.linear_model import LinearRegression

# Hours studied and the score each student got.
hours = np.array([[1], [2], [3], [4], [5], [6], [7]])
scores = np.array([48, 53, 61, 66, 73, 79, 85])

model = LinearRegression().fit(hours, scores)   # fit a straight line
print("Points per extra hour:", round(model.coef_[0], 1))
print("Score with 0 hours:", round(model.intercept_, 1))
print("Estimated score after 5.5 study hours:",
      round(model.predict([[5.5]])[0], 1))
