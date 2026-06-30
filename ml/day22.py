import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

print(" Day 22 — Visualizing Machine Learning\n")

data = {
    "hours": [1, 2, 3, 4, 5],
    "marks": [18, 42, 55, 78, 95]
}

df = pd.DataFrame(data)
X = df[["hours"]]
y = df["marks"]

model = LinearRegression()
model.fit(X, y)

predictions = model.predict(X)

plt.scatter(df["hours"], df["marks"])  #Plot actual data (dots)

plt.plot(df["hours"], predictions)


plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")

plt.show()