import pandas as pd

print(" Pandas Practice\n")

#Create data (with a missing value)
data = {
    "name": ["Mamata", "Soni", "Sudip", "Dibas"],
    "marks": [80, 60, None, 40]
}

df = pd.DataFrame(data)

#Show data
print("Original Data:\n")
print(df)

# Filter students who passed
print("\nStudents who passed (marks >= 50):\n")
passed = df[df["marks"] >= 50]
print(passed)

# Check missing values
print("\nMissing values:\n")
print(df.isnull())

#Fill missing values
df["marks"] = df["marks"].fillna(0)

print("\nAfter filling missing marks:\n")
print(df)