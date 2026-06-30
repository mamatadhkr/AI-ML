import pandas as pd
from sklearn.linear_model import LinearRegression

print("Understanding ML Behavior\n")
data = {
    "hours": [1, 2, 3, 4, 5, 6, 7],
    "sleep": [5, 6, 7, 5, 8, 6, 7],
    "marks": [20, 35, 55, 60, 85, 75, 95]}

df = pd.DataFrame(data)

print("Dataset:\n")
print(df)
X = df[["hours", "sleep"]]
y = df["marks"]

model = LinearRegression()
model.fit(X, y)

# Testing different inputs
test_data = pd.DataFrame({
    "hours": [2, 4, 6],
    "sleep": [6, 6, 6]})
predictions = model.predict(test_data)

print("\nTest Inputs:\n", test_data)
print("\nPredictions:")
for i in range(len(test_data)):
    print(f"Input {i+1} → Predicted Marks:", round(predictions[i], 2))