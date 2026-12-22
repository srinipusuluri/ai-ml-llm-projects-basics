import numpy as np
from sklearn.linear_model import LinearRegression
# Example sizes in square feet and prices in thousands of dollars.
sizes=np.array([[500],[700],[900],[1100],[1300],[1500]])
prices=np.array([150,190,230,270,310,350])
model=LinearRegression()
model.fit(sizes,prices)  # Learn a relationship from examples.
print("Estimated price for 1,000 sq ft: $",round(model.predict([[1000]])[0]*1000))
