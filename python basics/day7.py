print("Student Record System (Functions Version)")

students = []

#  to add student
def add_student():
    student = {}
    student["name"] = input("Enter name: ")
    student["age"] = int(input("Enter age: "))
    student["grade"] = input("Enter grade: ")
    
    students.append(student)
    print("Student added successfully\n")

# display students
def display_students():
    if not students:
        print("No students found\n")
        return
    
    print("\nAll Students:")
    for i in range(len(students)):
        print(f"\nStudent {i+1}")
        for key in students[i]:
            print(key, ":", students[i][key])

#  search student
def search_student():
    name = input("Enter name to search: ")
    
    for student in students:
        if student.get("name") == name:
            print("\nStudent Found:")
            print(student)
            return
    
    print("Student not found\n")


while True:
    print("\n1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Exit")
    
    choice = input("Enter choice: ")
    
    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        print("Exiting program...")
        break
    else:
        print("Invalid choice")