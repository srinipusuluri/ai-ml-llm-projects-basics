from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

iris = load_iris()   # 150 flowers, 4 measurements each, 3 types
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.25, random_state=42)

model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)   # learn yes/no questions about the sizes

accuracy = accuracy_score(y_test, model.predict(X_test))
print("Test accuracy:", round(accuracy * 100, 1), "%")

# sepal length, sepal width, petal length, petal width (cm)
flower = [[5.1, 3.5, 1.4, 0.2]]
print("Sample flower:", iris.target_names[model.predict(flower)[0]])
