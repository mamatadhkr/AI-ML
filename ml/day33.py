import pandas as pd
from sklearn.linear_model import LinearRegression
print(" Day 33 — Phone Usage vs Productivity\n")
# Read CSV 
df = pd.read_csv("phone_data.csv")
print("Dataset:\n")
print(df)
X = df[["phone_hours", "sleep_hours"]]
y = df["productivity"]
model = LinearRegression()
model.fit(X, y)
new_data = pd.DataFrame({
    "phone_hours": [2],
    "sleep_hours": [8]})
prediction = model.predict(new_data)
print("\nPredicted Productivity:")
print(round(prediction[0], 2))