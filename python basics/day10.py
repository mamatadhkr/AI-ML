import json

print("Student Manager System (Saved Data Version)")

FILE_NAME = "students.json"

# Load data from file
def load_data():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return []

# Save data to file
def save_data(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)

students = load_data()


# Add student
def add_student():
    name = input("Enter name: ").strip()

    if not name:
        print("Name cannot be empty\n")
        return

    try:
        age = int(input("Enter age: "))
    except:
        print("Invalid age input\n")
        return

    grade = input("Enter grade: ").strip()

    student = {
        "name": name,
        "age": age,
        "grade": grade
    }

    students.append(student)
    save_data(students)
    print("Student added and saved\n")


# Display students
def display_students():
    if not students:
        print("No students found\n")
        return

    print("\nAll Students:")
    for i, student in enumerate(students, start=1):
        print(f"\nStudent {i}")
        print("Name :", student.get("name"))
        print("Age  :", student.get("age"))
        print("Grade:", student.get("grade"))


# Search student
def search_student():
    name = input("Enter name to search: ").strip().lower()

    for student in students:
        if student.get("name").lower() == name:
            print("\nStudent Found:")
            print(student)
            return

    print("Student not found\n")


# Delete student
def delete_student():
    name = input("Enter name to delete: ").strip().lower()

    for student in students:
        if student.get("name").lower() == name:
            confirm = input("Are you sure? (yes/no): ")

            if confirm.lower() == "yes":
                students.remove(student)
                save_data(students)
                print("Student deleted and updated\n")
            else:
                print("Deletion cancelled\n")
            return

    print("Student not found\n")


# MENU
while True:
    print("\n===== MENU =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Exiting program...")
        break
    else:
        print("Invalid choice")