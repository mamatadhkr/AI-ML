import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
print("Day 35 — ML Prediction Line\n")
df = pd.read_csv("phone_data.csv")
print("Dataset:\n")
print(df)
X = df[["phone_hours"]]
y = df["productivity"]

#  Train model
model = LinearRegression()
model.fit(X, y)

#  Predict values
predictions = model.predict(X)

# Plot actual data
plt.scatter(df["phone_hours"], df["productivity"])
plt.plot(df["phone_hours"], predictions)
plt.xlabel("Phone Hours")
plt.ylabel("Productivity")
plt.title("Phone Usage vs Productivity")
plt.show()