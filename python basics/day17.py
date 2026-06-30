import pandas as pd

print(" Simple Pandas Start\n")

#Creating simple data
data = {
    "name": ["Ram", "Sita", "Hari"],
    "marks": [80, 60, 90]
}

#Convert to table
df = pd.DataFrame(data)

#Prints full table
print(df)