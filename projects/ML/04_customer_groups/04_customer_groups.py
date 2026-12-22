import numpy as np
from sklearn.cluster import KMeans

# Each row: monthly visits, dollars spent.
customers = np.array([[1, 20], [2, 25], [2, 35],
                      [8, 180], [9, 200], [10, 210],
                      [4, 90], [5, 100], [6, 110]])

kmeans = KMeans(n_clusters=3, random_state=7, n_init=10)
groups = kmeans.fit_predict(customers)   # no labels given

for person, group in zip(customers, groups):
    print(person, "belongs to group", group)
