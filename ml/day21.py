import pandas as pd
from sklearn.linear_model import LinearRegression

print(" Day 21 — Realistic Machine Learning\n")


data = {
    "hours": [1, 2, 3, 4, 5],
    "marks": [18, 42, 55, 78, 95]   # not perfect multiples now
}

df = pd.DataFrame(data)

print("Dataset:\n")
print(df)
X = df[["hours"]]
y = df["marks"]

model = LinearRegression()
model.fit(X, y)#train the model

new_data = pd.DataFrame({"hours": [6]})#predict for 6 hours study
pred = model.predict(new_data)

print("\nPrediction for 6 hours study:", round(pred[0], 2))