print("Hello Mamata")
name= input ("Enter your name:")
print("Welcome",  name)
age = input ("Enter your age:")
print("You are",age,"years old")
a= int(input("Enter first number:"))
b= int(input("Enter second number:"))
print ("sum:",a+b)
print("multiply:",a*b)
marks= int(input("enter marks:"))
if marks>= 50:
 print ("pass")
else:
 print("fail")
 num = int (input("enter number:"))
 if num%2==0:
  print("even")
 else :
  print("odd")

    
for i in range (1,6):
 print(i)
 
 print(" Student Result")

name = input("Enter name: ")
marks = int(input("Enter marks: "))

if marks >= 90:
    print("Grade: A+")
elif marks >= 75:
    print("Grade: A")
elif marks >= 60:
    print("Grade: B")
else:
    print("Grade: C")
print("Welcome to Simple Quiz App")

score = 0

# Q1
print("\nQ1: Capital of Nepal?")
print("a) Pokhara")
print("b) Kathmandu")
print("c) Bhaktapur")

ans1 = input("Your answer: ")

if ans1.lower() == "kathmandu":
    print("Correct")
    score += 1
else:
    print("Wrong! Correct answer is Kathmandu")


# Q2
print("\nQ2: 3 + 2 = ?")
print("a) 4")
print("b) 5")
print("c) 6")

ans2 = input("Your answer: ")

if ans2 == "5":
    print("Correct")
    score += 1
else:
    print("Wrong! Correct answer is 5")


# Q3
print("\nQ3: Python is?")
print("a) Snake")
print("b) Language")
print("c) Both")

ans3 = input("Your answer: ")

if ans3.lower() == "both":
    print("Correct")
    score += 1
else:
    print("Wrong! Correct answer is Both")



print("\n========================")
print("FINAL RESULT")
print("Score:", score, "/ 3")

percentage = (score / 3) * 100
print("Percentage:", percentage, "%")



if score == 3:
    print("Excellent! You got full marks!")
elif score == 2:
    print("Good job! Keep improving!")
elif score == 1:
    print("Not bad, keep practicing!")
else:
    print("Don't worry, try again!")



retry = input("\nDo you want to retry the quiz? (yes/no): ")

if retry.lower() == "yes":
    print("Restart the program to try again")
else:
    print("Thanks for playing")
secret_number = 7

guess = 0

while guess != secret_number:
    guess = int(input("Guess the number (1–10): "))

    if guess < secret_number:
        print("Too low")
    elif guess > secret_number:
        print("Too high")
    else:
        print("Correct! You won ")
print("Student List System")

students = []

n = int(input("How many students? "))

for i in range(n):
    name = input(f"Enter name of student {i+1}: ")
    students.append(name)

print("\nAll Students:")

for i in range(len(students)):
    print(i + 1, ".", students[i])

search = input("\nEnter name to search: ")

if search in students:
    print(search, "is in the list")
else:
    print(search, "not found")


print("\nTotal students:", len(students))
print("Unique Student Name System")

names = set()

n = int(input("How many names to enter? "))

for i in range(n):
    name = input(f"Enter name {i+1}: ")
    names.add(name)

print("\nUnique Names:")

for name in names:
    print(name)

print("\nTotal unique names:", len(names))

days = ("Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat")

print("\nDays of week:")
for day in days:
    print(day)

#day6

print("Student Record System")

students = []

# Number of students
n = int(input("How many students? "))

# Taking input
for i in range(n):
    print(f"\nEnter details for student {i+1}")
    
    student = {}
    student["name"] = input("Enter name: ")
    student["age"] = int(input("Enter age: "))
    student["grade"] = input("Enter grade: ")
    
    students.append(student)

# Display all students
print("\nAll Student Records:\n")

for i in range(len(students)):
    print(f"Student {i+1}:")
    
    for key in students[i]:
        print(key, ":", students[i][key])
    
    print("------------------")


#  SEARCH FEATURE 
search_name = input("\nEnter student name to search: ")

found = False

for student in students:
    if student.get("name") == search_name:
        print("\nStudent Found:")
        print(student)
        found = True

if not found:
    print("Student not found")


print("\nChecking non-existing key using get():")
print("Middle name:", students[0].get("middle_name", "Not Available"))


print("\nTotal students:", len(students))