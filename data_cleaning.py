import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/dirty_data.csv")

# Fill missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

# Remove duplicates
df = df.drop_duplicates()

# Save cleaned dataset
df.to_csv("outputs/cleaned_data.csv", index=False)

# Create summary report
report = f"""
DATA CLEANING REPORT
====================

Total Records: {len(df)}

Average Age: {df['Age'].mean():.2f}

Average Salary: {df['Salary'].mean():.2f}

Missing Values Remaining:
{df.isnull().sum()}

Duplicate Records Remaining:
{df.duplicated().sum()}
"""

with open("outputs/summary_report.txt", "w") as file:
    file.write(report)

# Create salary chart
plt.figure(figsize=(8,5))
plt.bar(df["Name"], df["Salary"])

plt.title("Employee Salary Distribution")
plt.xlabel("Employee Name")
plt.ylabel("Salary")

plt.savefig("outputs/salary_chart.png")

print("Project Completed Successfully!")