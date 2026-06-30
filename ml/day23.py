import pandas as pd
from sklearn.linear_model import LinearRegression

print(" Day 23 — Checking Model Accuracy\n")


data = {
    "hours": [1, 2, 3, 4, 5],
    "marks": [18, 42, 55, 78, 95]
}

df = pd.DataFrame(data)


X = df[["hours"]]
y = df["marks"]


model = LinearRegression()
model.fit(X, y)


score = model.score(X, y) #Checking accuracy (R² score)

print("Model Accuracy (R² score):", round(score, 2))