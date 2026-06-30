import pandas as pd
from sklearn.linear_model import LinearRegression
print("Live Productivity Predictor\n")
df = pd.read_csv("phone_data.csv")
X = df[["phone_hours", "sleep_hours"]]
y = df["productivity"]
model = LinearRegression()
model.fit(X, y)
phone = float(input("Enter phone usage hours: "))
sleep = float(input("Enter sleep hours: "))
new_data = pd.DataFrame({
    "phone_hours": [phone],
    "sleep_hours": [sleep]})
prediction = model.predict(new_data)
print("\nPredicted Productivity:")
print(round(prediction[0], 2))