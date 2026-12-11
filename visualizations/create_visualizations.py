from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --------------------------------------------------
# 1. PROJECT PATHS AND DATA LOADING
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_DIR / "dataset" / "cleaned_hr_dataset.csv"
OUTPUT_DIR = PROJECT_DIR / "visualizations" / "charts"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

# Basic data preparation
df["JoiningDate"] = pd.to_datetime(df["JoiningDate"], errors="coerce")

sns.set_theme(style="whitegrid", palette="deep")
plt.rcParams["figure.figsize"] = (10, 6)
plt.rcParams["axes.titlesize"] = 15
plt.rcParams["axes.titleweight"] = "bold"
plt.rcParams["axes.labelsize"] = 11

print("Dataset loaded successfully.")
print(f"Records: {len(df)}")
print(f"Charts will be saved in: {OUTPUT_DIR}")


# --------------------------------------------------
# 2. HELPER FUNCTION TO SAVE CHARTS
# --------------------------------------------------


def save_chart(filename):
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / filename, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"Created: {filename}")


# --------------------------------------------------
# 3. EMPLOYEE DISTRIBUTION BY DEPARTMENT
# --------------------------------------------------

department_counts = df["Department"].value_counts().sort_values(ascending=False)

plt.figure()
ax = sns.barplot(x=department_counts.index, y=department_counts.values)

plt.title("Employee Distribution by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.xticks(rotation=25)

for container in ax.containers:
    ax.bar_label(container, padding=3)

save_chart("01_department_distribution.png")


# --------------------------------------------------
# 4. OVERALL ATTRITION DISTRIBUTION
# --------------------------------------------------

attrition_counts = df["Attrition"].value_counts()

plt.figure()
plt.pie(
    attrition_counts.values,
    labels=attrition_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"edgecolor": "white"},
)

plt.title("Overall Employee Attrition Distribution")
plt.axis("equal")

save_chart("02_attrition_distribution.png")


# --------------------------------------------------
# 5. DEPARTMENT-WISE ATTRITION RATE
# --------------------------------------------------

department_attrition = df.groupby("Department").agg(
    Employees=("EmployeeID", "count"),
    Attrition=("Attrition", lambda x: (x == "Yes").sum()),
)

department_attrition["Attrition Rate (%)"] = (
    department_attrition["Attrition"] / department_attrition["Employees"] * 100
)

department_attrition = department_attrition.sort_values(
    "Attrition Rate (%)", ascending=False
)

plt.figure()
ax = sns.barplot(
    data=department_attrition.reset_index(), x="Department", y="Attrition Rate (%)"
)

plt.title("Department-Wise Employee Attrition Rate")
plt.xlabel("Department")
plt.ylabel("Attrition Rate (%)")
plt.xticks(rotation=25)

for container in ax.containers:
    ax.bar_label(container, fmt="%.1f%%", padding=3)

save_chart("03_department_attrition_rate.png")


# --------------------------------------------------
# 6. AGE DISTRIBUTION
# --------------------------------------------------

plt.figure()
sns.histplot(data=df, x="Age", bins=15, kde=True)

plt.title("Age Distribution of Employees")
plt.xlabel("Age (Years)")
plt.ylabel("Number of Employees")

save_chart("04_age_distribution.png")


# --------------------------------------------------
# 7. MONTHLY INCOME DISTRIBUTION
# --------------------------------------------------

plt.figure()
sns.histplot(data=df, x="MonthlyIncome", bins=20, kde=True)

plt.title("Monthly Income Distribution")
plt.xlabel("Monthly Income (₹)")
plt.ylabel("Number of Employees")
plt.ticklabel_format(style="plain", axis="x")

save_chart("05_monthly_income_distribution.png")


# --------------------------------------------------
# 8. MONTHLY INCOME BY DEPARTMENT
# --------------------------------------------------

plt.figure()
sns.boxplot(data=df, x="Department", y="MonthlyIncome")

plt.title("Monthly Income Comparison Across Departments")
plt.xlabel("Department")
plt.ylabel("Monthly Income (₹)")
plt.xticks(rotation=25)
plt.ticklabel_format(style="plain", axis="y")

save_chart("06_income_by_department.png")


# --------------------------------------------------
# 9. YEARS AT COMPANY DISTRIBUTION
# --------------------------------------------------

plt.figure()
sns.histplot(data=df, x="YearsAtCompany", bins=9, discrete=True)

plt.title("Employee Tenure Distribution")
plt.xlabel("Years at Company")
plt.ylabel("Number of Employees")

save_chart("07_tenure_distribution.png")


# --------------------------------------------------
# 10. PERFORMANCE RATING DISTRIBUTION
# --------------------------------------------------

performance_counts = df["PerformanceRating"].value_counts().sort_index()

plt.figure()
ax = sns.barplot(x=performance_counts.index.astype(str), y=performance_counts.values)

plt.title("Employee Performance Rating Distribution")
plt.xlabel("Performance Rating")
plt.ylabel("Number of Employees")

for container in ax.containers:
    ax.bar_label(container, padding=3)

save_chart("08_performance_rating.png")


# --------------------------------------------------
# 11. JOB SATISFACTION DISTRIBUTION
# --------------------------------------------------

satisfaction_counts = df["JobSatisfaction"].value_counts().sort_index()

plt.figure()
ax = sns.barplot(x=satisfaction_counts.index.astype(str), y=satisfaction_counts.values)

plt.title("Employee Job Satisfaction Distribution")
plt.xlabel("Job Satisfaction Rating")
plt.ylabel("Number of Employees")

for container in ax.containers:
    ax.bar_label(container, padding=3)

save_chart("09_job_satisfaction.png")


# --------------------------------------------------
# 12. EXPORT DEPARTMENT ATTRITION SUMMARY
# --------------------------------------------------

department_attrition.reset_index().to_csv(
    OUTPUT_DIR / "department_attrition_summary.csv", index=False
)

print("\nAll visualizations generated successfully!")
print("Total charts created: 9")
print("Department attrition summary exported successfully.")
