import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

print(" Day 32 — Visualizing Machine Learning\n")

data = {
    "hours": [1, 2, 3, 4, 5],
    "marks": [20, 40, 60, 80, 100]
}
df = pd.DataFrame(data)
X = df[["hours"]]
y = df["marks"]

model = LinearRegression()
model.fit(X, y)
predicted = model.predict(X)
plt.scatter(df["hours"], df["marks"])   # actual points
plt.plot(df["hours"], predicted)        # prediction line

plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")

plt.show()