import pandas as pd

print("Student Result Analyzer\n")
data = {
    "name": ["Ram", "Sita", "Hari", "Gita"],
    "marks": [80, 45, 90, 60]
}

df = pd.DataFrame(data)
print("Full Data:\n")
print(df)

# Adding result column
df["result"] = df["marks"].apply(lambda x: "Pass" if x >= 50 else "Fail")

print("\nWith Result:\n")
print(df)
passed = df[df["result"] == "Pass"]

print("\nPassed Students:\n")
print(passed)
failed = df[df["result"] == "Fail"]

print("\nFailed Students:\n")
print(failed)
avg = df["marks"].mean()
print("\nClass Average:", avg)