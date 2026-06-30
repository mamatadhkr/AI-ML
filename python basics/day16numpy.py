import numpy as np

print(" NumPy Practice\n")

#Create array
marks = np.array([30, 50, 70, 90])

print("Marks:", marks)

# Add 5 bonus marks
bonus = marks + 5
print("\nAfter bonus:", bonus)

#Multiply marks
double = marks * 2
print("\nDouble marks:", double)

# Find average
avg = np.mean(marks)
print("\nAverage marks:", avg)

#Find highest marks
max_marks = np.max(marks)
print("Highest marks:", max_marks)

# Find lowest marks
min_marks = np.min(marks)
print("Lowest marks:", min_marks)