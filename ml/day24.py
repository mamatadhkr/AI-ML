import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

print(" Train/Test Split\n")
data = {
    "hours": [1, 2, 3, 4, 5, 6, 7],
    "marks": [18, 42, 55, 78, 95, 110, 120]
}

df = pd.DataFrame(data)

X = df[["hours"]]
y = df["marks"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3) #Spliting data (70% train, 30% test)

model = LinearRegression()
model.fit(X_train, y_train)

score = model.score(X_test, y_test) #Checking accuracy on test data

print("Model Accuracy on test data:", round(score, 2))