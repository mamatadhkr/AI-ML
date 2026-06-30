import pandas as pd

FILE = "students.csv"
def load_data():
    try:
        df = pd.read_csv(FILE)
        return df.to_dict(orient="records")
    except:
        return []

def save_data(students):
    df = pd.DataFrame(students)
    df.to_csv(FILE, index=False)

def add_student(students):#feature students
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

    save_data(students)
    print("Student saved!\n")

def view_students(students):
    if not students:
        print("No data available\n")
        return

    df = pd.DataFrame(students)

    print("\n Students:\n")
    print(df)

    df["result"] = df["marks"].apply(lambda x: "Pass" if x >= 50 else "Fail")

    print("\nResults:\n")
    print(df[["name", "marks", "result"]])

def main():
    students = load_data()

    while True:
        print(" MENU")
        print("1. Add Student")
        print("2. View Students")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice\n")

main()