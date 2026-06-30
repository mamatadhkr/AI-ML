import pandas as pd
from sklearn.linear_model import LinearRegression
import os

print(" Day 40 — Productivity Prediction History\n")
df = pd.read_csv("phone_data.csv")
X = df[["phone_hours", "sleep_hours"]]
y = df["productivity"]

model = LinearRegression()
model.fit(X, y)
phone = float(input("Enter phone usage hours: "))
sleep = float(input("Enter sleep hours: "))
new_data = pd.DataFrame({
    "phone_hours": [phone],
    "sleep_hours": [sleep]
})
prediction = model.predict(new_data)[0]
if prediction >= 80:
    level = "High"
elif prediction >= 60:
    level = "Medium"
else:
    level = "Low"
print("\nPredicted Productivity:", round(prediction, 2))
print("Level:", level)
history = pd.DataFrame({
    "phone_hours": [phone],
    "sleep_hours": [sleep],
    "predicted_productivity": [round(prediction, 2)],
    "level": [level]})
file_name = "prediction_history.csv"
if os.path.exists(file_name):
    history.to_csv(file_name, mode="a", header=False, index=False)
else:
    history.to_csv(file_name, index=False)
print("\nPrediction saved to history.")