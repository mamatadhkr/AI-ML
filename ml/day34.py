import pandas as pd
import matplotlib.pyplot as plt
print(" Day 34 — Visualizing Real Dataset\n")
df = pd.read_csv("phone_data.csv")
print("Dataset:\n")
print(df)
# Create graph
plt.scatter(df["phone_hours"], df["productivity"])

plt.xlabel("Phone Hours")
plt.ylabel("Productivity")
plt.title("Phone Usage vs Productivity")
#Shows graph
plt.show()