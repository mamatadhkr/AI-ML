import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
print(" Day 37 — Checking Model Accuracy\n")
df = pd.read_csv("phone_data.csv")
print("Dataset:\n")
print(df)
#  Input and output
X = df[["phone_hours"]]
y = df["productivity"]
#Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42)
model = LinearRegression()
model.fit(X_train, y_train)
# Checking accuracy score
score = model.score(X_test, y_test)
print("\nModel Score:")
print(round(score, 2))