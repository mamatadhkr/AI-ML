import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
print(" Day 36 — Train and Test Data\n")
df = pd.read_csv("phone_data.csv")
print("Dataset:\n")
print(df)
X = df[["phone_hours"]]
y = df["productivity"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42)
print("\nTraining Data:\n")
print(X_train)
print("\nTesting Data:\n")
print(X_test)
model = LinearRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)
print("\nPredictions:\n")
for i in range(len(predictions)):
    print(
        "Phone Hours:",
        X_test.iloc[i, 0],
        "| Predicted Productivity:",
        round(predictions[i], 2)
    )