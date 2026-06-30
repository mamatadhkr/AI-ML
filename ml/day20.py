import pandas as pd
from sklearn.linear_model import LinearRegression

print(" Day 20 — Pandas + Machine Learning\n")


data = {
    "hours": [1, 2, 3, 4, 5],
    "marks": [20, 40, 60, 80, 100]
}

df = pd.DataFrame(data)

print("Dataset:\n")
print(df)

#Select input (X) and output (y)
X = df[["hours"]]
y = df["marks"]

model = LinearRegression()

model.fit(X, y)
new_data = pd.DataFrame({"hours": [6]})  
pred = model.predict(new_data)

print("\nPrediction for 6 hours study:", round(pred[0], 2))