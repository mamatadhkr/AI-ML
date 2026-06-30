import pandas as pd
from sklearn.linear_model import LinearRegression

print("Day 25 — Multiple Inputs\n")

data = {
    "hours": [1, 2, 3, 4, 5],
    "sleep": [6, 7, 6, 8, 7],
    "marks": [20, 40, 50, 80, 90]}
df = pd.DataFrame(data)
print("Dataset:\n")
print(df)
# Inputs (2 columns now)
X = df[["hours", "sleep"]]
y = df["marks"]

model = LinearRegression()
model.fit(X, y)
new_data = pd.DataFrame({
    "hours": [6],
    "sleep": [7]
})

pred = model.predict(new_data)

print("\nPrediction:", round(pred[0], 2))