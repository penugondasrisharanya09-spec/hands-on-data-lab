# Hands-On Data Lab Implementation
# Run: python analysis.py
# Or open this file in Jupyter Notebook and run each section in a cell.

import pandas as pd
import matplotlib.pyplot as plt

# 1. Load data
df = pd.read_csv("student_performance.csv")
print("First five rows:")
print(df.head())

# 2. Inspect and understand the data
print("\nDataset information:")
print(df.info())
print("\nSummary statistics:")
print(df.describe())

# 3. Data manipulation
print("\nMissing values:")
print(df.isnull().sum())

# Add a simple performance category
df["Performance"] = df["Marks"].apply(
    lambda mark: "Good" if mark >= 75 else ("Average" if mark >= 60 else "Needs Improvement")
)

# Filter students scoring 75 or above
high_performers = df[df["Marks"] >= 75]
print("\nStudents scoring 75 or above:")
print(high_performers[["Student", "Marks", "Performance"]])

# Group by department and calculate average marks
department_summary = df.groupby("Department")["Marks"].mean().sort_values(ascending=False)
print("\nAverage marks by department:")
print(department_summary)

# 4. Basic analysis
print("\nCorrelation between study hours and marks:")
print(df[["Study_Hours", "Marks"]].corr())

# 5. Visualization
plt.figure(figsize=(8, 5))
plt.bar(department_summary.index, department_summary.values)
plt.title("Average Marks by Department")
plt.xlabel("Department")
plt.ylabel("Average Marks")
plt.tight_layout()
plt.savefig("department_average_marks.png")
plt.show()

plt.figure(figsize=(8, 5))
plt.scatter(df["Study_Hours"], df["Marks"])
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.tight_layout()
plt.savefig("study_hours_vs_marks.png")
plt.show()

print("\nAnalysis completed. Charts saved as PNG files.")
