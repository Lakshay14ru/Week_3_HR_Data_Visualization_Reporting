import pandas as pd

df = pd.read_csv("dataset/cleaned_hr_dataset.csv")

print("Total Employees:", len(df))
print("Attrition Yes:", (df["Attrition"] == "Yes").sum())
print("Attrition No:", (df["Attrition"] == "No").sum())

rate = (df["Attrition"] == "Yes").mean() * 100
print("Overall Attrition Rate:", round(rate, 2), "%")

print("\nDepartment-wise Attrition:")

summary = df.groupby("Department").agg(
    Employees=("EmployeeID", "count"),
    Left=("Attrition", lambda x: (x == "Yes").sum())
)

summary["Rate (%)"] = (
    summary["Left"] / summary["Employees"] * 100
).round(2)

print(summary.to_string())