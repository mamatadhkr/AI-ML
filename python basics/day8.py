print("Student Manager System")

students = []

# Add student
def add_student():
    student = {}
    student["name"] = input("Enter name: ")
    student["age"] = int(input("Enter age: "))
    student["grade"] = input("Enter grade: ")
    
    students.append(student)
    print("Student added successfully\n")


# Display students
def display_students():
    if not students:
        print("No students found\n")
        return
    
    print("\nAll Students:")
    for i, student in enumerate(students):
        print(f"\nStudent {i+1}")
        for key, value in student.items():
            print(key, ":", value)


# Search student
def search_student():
    name = input("Enter name to search: ")
    
    for student in students:
        if student.get("name") == name:
            print("\nStudent Found:")
            print(student)
            return
    
    print("Student not found\n")


# Delete student (NEW 🔥)
def delete_student():
    name = input("Enter name to delete: ")
    
    for student in students:
        if student.get("name") == name:
            students.remove(student)
            print("Student deleted successfully\n")
            return
    
    print("Student not found\n")


# MAIN MENU LOOP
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