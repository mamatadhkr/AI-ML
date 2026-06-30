students = [
    {"name": "Ram", "marks": 80},
    {"name": "Sita", "marks": 40}
]

for student in students:
    if student["marks"] >= 50:
        print(student["name"], "Pass")
    else:
        print(student["name"], "Fail")