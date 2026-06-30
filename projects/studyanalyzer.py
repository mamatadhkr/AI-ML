import pandas as pd
from sklearn.linear_model import LinearRegression

print(" Study Performance Analyzer\n")

students = []

n = int(input("How many students? "))

for i in range(n):
    print(f"\nEnter details for Student {i+1}")
    name = input("Name: ")
    hours = float(input("Study hours: "))
    sleep = float(input("Sleep hours: "))
    marks = float(input("Marks: "))

    students.append({
        "name": name,
        "hours": hours,
        "sleep": sleep,
        "marks": marks
    })

df = pd.DataFrame(students) #converting to dataframe

print("\n All Students:\n")
print(df)

df["result"] = df["marks"].apply(lambda x: "Pass" if x >= 50 else "Fail")

print("\n Results:\n")
print(df[["name", "marks", "result"]])


avg = df["marks"].mean() #calculates avg
print("\n Average Marks:", round(avg, 2))

X = df[["hours", "sleep"]]
y = df["marks"]

model = LinearRegression()
model.fit(X, y)


print("\n Predict New Student") # Predicts new student

h = float(input("Study hours: "))
s = float(input("Sleep hours: "))

new_data = pd.DataFrame({
    "hours": [h],
    "sleep": [s]
})

pred = model.predict(new_data)
marks = round(pred[0], 2)

print("\nPredicted Marks:", marks)

if marks >= 50:
    print("Result: Pass")
else:
    print("Result: Fail")