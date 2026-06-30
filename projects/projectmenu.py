import pandas as pd
from sklearn.linear_model import LinearRegression

students = []

def add_student():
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

    print("Student added successfully!\n")


def view_students():
    if len(students) == 0:
        print("No data available\n")
        return

    df = pd.DataFrame(students)
    print("\nStudent Data:\n")
    print(df)

    df["result"] = df["marks"].apply(lambda x: "Pass" if x >= 50 else "Fail")
    print("\n📌 Results:\n")
    print(df[["name", "marks", "result"]])


def predict_marks():
    if len(students) == 0:
        print("Add students first!\n")
        return

    df = pd.DataFrame(students)

    X = df[["hours", "sleep"]]
    y = df["marks"]

    model = LinearRegression()
    model.fit(X, y)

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
        print("Result: Pass\n")
    else:
        print("Result: Fail\n")


while True:
    print(" MENU")
    print("1. Add Student")
    print("2. View Students")
    print("3. Predict Marks")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        predict_marks()
    elif choice == "4":
        print("Exiting program...")
        break
    else:
        print("Invalid choice\n")