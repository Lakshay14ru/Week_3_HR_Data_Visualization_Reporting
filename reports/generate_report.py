from pathlib import Path
import pandas as pd
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

# ==========================================================
# 1. PATHS AND DATA
# ==========================================================

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_DIR / "dataset" / "cleaned_hr_dataset.csv"
CHART_DIR = PROJECT_DIR / "visualizations" / "charts"
REPORT_DIR = PROJECT_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

OUTPUT_FILE = REPORT_DIR / "Week_3_HR_Data_Visualization_and_Reporting.docx"

df = pd.read_csv(DATA_PATH)
df["JoiningDate"] = pd.to_datetime(df["JoiningDate"], errors="coerce")

# ==========================================================
# 2. CALCULATE METRICS FROM THE DATASET
# ==========================================================

total_employees = len(df)
attrition_yes = int((df["Attrition"] == "Yes").sum())
attrition_no = int((df["Attrition"] == "No").sum())
attrition_rate = attrition_yes / total_employees * 100

average_age = df["Age"].mean()
median_age = df["Age"].median()
average_income = df["MonthlyIncome"].mean()
median_income = df["MonthlyIncome"].median()
average_tenure = df["YearsAtCompany"].mean()
average_performance = df["PerformanceRating"].mean()
average_satisfaction = df["JobSatisfaction"].mean()

department_counts = df["Department"].value_counts().sort_values(ascending=False)

department_summary = df.groupby("Department").agg(
    Employees=("EmployeeID", "count"),
    Attrition=("Attrition", lambda x: (x == "Yes").sum()),
    Average_Income=("MonthlyIncome", "mean"),
    Average_Tenure=("YearsAtCompany", "mean"),
)

department_summary["Attrition_Rate"] = (
    department_summary["Attrition"] / department_summary["Employees"] * 100
)

department_summary = department_summary.sort_values("Attrition_Rate", ascending=False)

highest_department = department_summary.index[0]
lowest_department = department_summary.index[-1]

# ==========================================================
# 3. DOCUMENT FORMATTING HELPERS
# ==========================================================

doc = Document()

section = doc.sections[0]
section.top_margin = Inches(0.7)
section.bottom_margin = Inches(0.7)
section.left_margin = Inches(0.8)
section.right_margin = Inches(0.8)

styles = doc.styles

styles["Normal"].font.name = "Aptos"
styles["Normal"].font.size = Pt(10)
styles["Normal"].font.color.rgb = RGBColor(45, 55, 65)

for style_name in ["Heading 1", "Heading 2", "Heading 3"]:
    styles[style_name].font.name = "Aptos Display"
    styles[style_name].font.color.rgb = RGBColor(20, 70, 110)

styles["Heading 1"].font.size = Pt(18)
styles["Heading 2"].font.size = Pt(14)
styles["Heading 3"].font.size = Pt(11)


def add_paragraph(text, bold_start=None):
    p = doc.add_paragraph()
    if bold_start and text.startswith(bold_start):
        p.add_run(bold_start).bold = True
        p.add_run(text[len(bold_start) :])
    else:
        p.add_run(text)
    return p


def add_bullet(text):
    doc.add_paragraph(text, style="List Bullet")


def shade_cell(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def add_table(headers, rows):
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Light Shading Accent 1"

    for i, header in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = str(header)
        shade_cell(cell, "16466E")
        for run in cell.paragraphs[0].runs:
            run.font.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)

    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = str(value)
            cells[i].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

    doc.add_paragraph()
    return table


def add_chart(filename, title, explanation, interpretation, rationale):
    chart_path = CHART_DIR / filename

    doc.add_heading(title, level=2)

    if chart_path.exists():
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(chart_path), width=Inches(5.8))
    else:
        add_paragraph(f"Chart file not found: {filename}")

    add_paragraph("Purpose: " + explanation, "Purpose:")
    add_paragraph("Interpretation: " + interpretation, "Interpretation:")
    add_paragraph("Design rationale: " + rationale, "Design rationale:")


# ==========================================================
# 4. COVER PAGE
# ==========================================================

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run("\n\n\n")

title = p.add_run("HR DATA VISUALIZATION\n& REPORTING")
title.bold = True
title.font.size = Pt(27)
title.font.color.rgb = RGBColor(20, 70, 110)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
subtitle = p.add_run("\nTransforming HR Data into Meaningful Visual Insights")
subtitle.font.size = Pt(15)
subtitle.font.color.rgb = RGBColor(80, 100, 120)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run(
    "\n\nWeek 3 Internship Project\n"
    "Data Visualization & Reporting\n\n"
    "Prepared by: Lakshay Kundariya\n"
    "BCA – Data Science\n"
    "Apex University, Jaipur\n"
    "\nDataset: 500 simulated HR employee records"
)

doc.add_page_break()

# ==========================================================
# 5. EXECUTIVE SUMMARY
# ==========================================================

doc.add_heading("Executive Summary", level=1)

add_paragraph(
    "This project focuses on transforming a cleaned HR employee dataset "
    "into meaningful visualizations and a structured analytical report. "
    "The objective is to communicate employee demographics, departmental "
    "distribution, salary patterns, performance, job satisfaction and "
    "attrition information in a format that can be understood by both "
    "technical and non-technical readers."
)

add_paragraph(
    f"The dataset contains {total_employees} employee records. "
    f"It includes {attrition_yes} employees marked with attrition status "
    f"'Yes' and {attrition_no} marked 'No', resulting in an overall "
    f"attrition rate of {attrition_rate:.2f}%."
)

add_paragraph(
    f"The department-wise comparison shows that {highest_department} "
    f"has the highest observed attrition rate "
    f"({department_summary.loc[highest_department, 'Attrition_Rate']:.2f}%), "
    f"while {lowest_department} has the lowest "
    f"({department_summary.loc[lowest_department, 'Attrition_Rate']:.2f}%). "
    "These are descriptive results from a simulated dataset and should "
    "not be treated as proof of the causes of employee attrition."
)

doc.add_heading("Project Objectives", level=2)
for item in [
    "Present important HR metrics through clear visualizations.",
    "Compare employee distribution across departments.",
    "Examine the overall and department-wise attrition patterns.",
    "Explore age, income and tenure distributions.",
    "Present performance rating and job satisfaction distributions.",
    "Communicate findings and practical areas for further HR investigation.",
]:
    add_bullet(item)

# ==========================================================
# 6. DATASET OVERVIEW
# ==========================================================

doc.add_heading("1. Dataset Overview", level=1)

add_paragraph(
    "The analysis uses the cleaned HR dataset prepared during the "
    "previous project phase. It contains employee-level information "
    "covering demographic, departmental, compensation, tenure, "
    "performance, satisfaction and attrition attributes."
)

add_table(
    ["Dataset Property", "Value"],
    [
        ["Total records", total_employees],
        ["Total columns", len(df.columns)],
        ["Missing cells", int(df.isna().sum().sum())],
        ["Duplicate rows", int(df.duplicated().sum())],
        ["Unique employee IDs", int(df["EmployeeID"].nunique())],
        ["Departments", int(df["Department"].nunique())],
    ],
)

add_paragraph(
    "The dataset was checked for missing values and duplicate records "
    "before visualization. The report uses the cleaned dataset as its "
    "source so that all charts and summary metrics are based on the "
    "same records."
)

doc.add_heading("Important Dataset Fields", level=2)

add_table(
    ["Field", "Description"],
    [
        ["EmployeeID", "Unique employee record identifier."],
        ["Age", "Employee age in years."],
        ["Gender", "Recorded gender category."],
        ["Department", "Department assigned to the employee."],
        ["JobRole", "Recorded job role."],
        ["Education", "Education category."],
        ["MonthlyIncome", "Employee monthly income."],
        ["JoiningDate", "Recorded joining date."],
        ["YearsAtCompany", "Recorded years at the company."],
        ["PerformanceRating", "Performance rating value."],
        ["JobSatisfaction", "Job satisfaction rating value."],
        ["Attrition", "Recorded attrition status: Yes or No."],
    ],
)

# ==========================================================
# 7. DASHBOARD AND VISUALIZATION METHODOLOGY
# ==========================================================

doc.add_heading("2. Dashboard Design and Methodology", level=1)

add_paragraph(
    "A Python-based interactive dashboard was developed using Streamlit "
    "and Plotly. It presents key HR indicators and allows users to filter "
    "the employee records by department, gender and education."
)

add_paragraph(
    "The dashboard includes KPI cards for total employees, average age, "
    "average monthly income and attrition rate. Supporting charts display "
    "department distribution, gender distribution, attrition distribution, "
    "department-wise attrition, age, tenure, income, performance and "
    "job satisfaction."
)

doc.add_heading("Visualization Design Principles", level=2)

for item in [
    "Bar charts are used to compare values across categories.",
    "Donut and pie charts are used to show proportions of a whole.",
    "Histograms are used to examine the distribution of numerical variables.",
    "Box plots are used to compare income distributions and identify spread.",
    "Clear titles, axis labels and data annotations improve readability.",
    "Consistent formatting makes the charts easier to compare.",
]:
    add_bullet(item)

doc.add_heading("Tools and Technologies", level=2)

add_table(
    ["Tool", "Purpose"],
    [
        ["Python", "Main programming language."],
        ["Pandas", "Dataset loading, grouping and calculations."],
        ["Matplotlib", "Static chart generation."],
        ["Seaborn", "Statistical visualization and chart styling."],
        ["Plotly", "Interactive dashboard charts."],
        ["Streamlit", "Dashboard interface."],
        ["Microsoft Word", "Report preparation."],
    ],
)

# ==========================================================
# 8. KEY HR METRICS
# ==========================================================

doc.add_heading("3. Key HR Metrics", level=1)

add_table(
    ["Metric", "Calculated Result"],
    [
        ["Total employees", f"{total_employees:,}"],
        ["Average age", f"{average_age:.2f} years"],
        ["Median age", f"{median_age:.2f} years"],
        ["Average monthly income", f"₹{average_income:,.2f}"],
        ["Median monthly income", f"₹{median_income:,.2f}"],
        ["Average years at company", f"{average_tenure:.2f} years"],
        ["Average performance rating", f"{average_performance:.2f}"],
        ["Average job satisfaction", f"{average_satisfaction:.2f}"],
        ["Overall attrition rate", f"{attrition_rate:.2f}%"],
    ],
)

add_paragraph(
    "The mean provides an overall average, while the median represents "
    "the middle observation after sorting the values. Considering both "
    "measures helps readers understand the central tendency of age and "
    "income without relying on the average alone."
)

# ==========================================================
# 9. VISUALIZATION ANALYSIS
# ==========================================================

doc.add_heading("4. Visualization Analysis and Findings", level=1)

add_chart(
    "01_department_distribution.png",
    "4.1 Employee Distribution by Department",
    "To compare the number of employee records assigned to each department.",
    (
        f"{department_counts.index[0]} has the largest employee count "
        f"({department_counts.iloc[0]}), while "
        f"{department_counts.index[-1]} has the smallest "
        f"({department_counts.iloc[-1]}). The chart helps identify "
        "how the dataset is distributed across departments."
    ),
    "A bar chart makes category sizes easy to compare. Data labels "
    "provide exact counts without requiring visual estimation.",
)

add_chart(
    "02_attrition_distribution.png",
    "4.2 Overall Employee Attrition Distribution",
    "To show the proportion of employees in each recorded attrition category.",
    (
        f"{attrition_yes} employees ({attrition_rate:.2f}%) are marked "
        f"'Yes', while {attrition_no} ({attrition_no / total_employees * 100:.2f}%) "
        "are marked 'No'. The two categories are nearly balanced in this dataset."
    ),
    "A pie chart communicates the composition of two categories as parts "
    "of the total employee records.",
)

add_chart(
    "03_department_attrition_rate.png",
    "4.3 Department-Wise Employee Attrition Rate",
    "To compare the percentage of employees marked with attrition status "
    "Yes within each department.",
    (
        f"{highest_department} records the highest observed rate "
        f"({department_summary.loc[highest_department, 'Attrition_Rate']:.2f}%), "
        f"and {lowest_department} records the lowest "
        f"({department_summary.loc[lowest_department, 'Attrition_Rate']:.2f}%). "
        "Each department's rate is calculated using its own employee count "
        "as the denominator."
    ),
    "A sorted bar chart makes differences between departmental percentages "
    "easy to identify. Rates are more suitable than raw attrition counts "
    "when department sizes differ.",
)

add_chart(
    "04_age_distribution.png",
    "4.4 Employee Age Distribution",
    "To examine how employee ages are distributed across the dataset.",
    (
        f"The average age is {average_age:.2f} years and the median age is "
        f"{median_age:.2f} years. The histogram shows the frequency of "
        "employees across age intervals and helps reveal the overall "
        "shape and spread of the age distribution."
    ),
    "A histogram groups continuous numerical values into intervals. "
    "The distribution curve provides an additional visual guide to "
    "the shape of the data.",
)

add_chart(
    "05_monthly_income_distribution.png",
    "4.5 Monthly Income Distribution",
    "To understand the spread and concentration of monthly income values.",
    (
        f"Average monthly income is ₹{average_income:,.2f}, while the "
        f"median is ₹{median_income:,.2f}. Comparing these values with "
        "the histogram helps assess whether income values are concentrated "
        "around a central range or spread across a wider range."
    ),
    "A histogram is appropriate for numerical income data because it "
    "shows frequency across income intervals.",
)

add_chart(
    "06_income_by_department.png",
    "4.6 Monthly Income Comparison Across Departments",
    "To compare monthly income distributions across departments.",
    (
        "The box plot displays the median, interquartile range and "
        "potentially unusual observations for each department. It helps "
        "compare both typical income levels and variation within groups. "
        "The visual comparison alone does not establish why differences exist."
    ),
    "Box plots summarize distributions compactly and make differences "
    "in spread and central values easier to compare.",
)

add_chart(
    "07_tenure_distribution.png",
    "4.7 Employee Tenure Distribution",
    "To examine the recorded number of years employees have spent at the company.",
    (
        f"The average recorded tenure is {average_tenure:.2f} years. "
        "The histogram shows how employee records are distributed across "
        "tenure values, including employees with shorter and longer "
        "recorded tenure."
    ),
    "A histogram is suitable for showing the frequency of numerical "
    "tenure values. The chart describes the available records and is "
    "not a longitudinal employee-retention analysis.",
)

performance_counts = df["PerformanceRating"].value_counts().sort_index()
satisfaction_counts = df["JobSatisfaction"].value_counts().sort_index()

add_chart(
    "08_performance_rating.png",
    "4.8 Employee Performance Rating Distribution",
    "To show the number of records at each performance rating.",
    (
        f"The average performance rating is {average_performance:.2f}. "
        f"The most frequently recorded rating is "
        f"{performance_counts.idxmax()} "
        f"({performance_counts.max()} employees). The chart shows how "
        "ratings are distributed rather than evaluating individual employees."
    ),
    "A bar chart is suitable for comparing the frequency of discrete "
    "rating categories. Integer categories are displayed separately.",
)

add_chart(
    "09_job_satisfaction.png",
    "4.9 Employee Job Satisfaction Distribution",
    "To display the frequency of each recorded job satisfaction rating.",
    (
        f"The average job satisfaction rating is {average_satisfaction:.2f}. "
        f"The most frequently recorded rating is "
        f"{satisfaction_counts.idxmax()} "
        f"({satisfaction_counts.max()} employees). The distribution can "
        "help identify which rating categories are most common."
    ),
    "A bar chart clearly compares the counts of discrete satisfaction "
    "rating categories.",
)

# ==========================================================
# 10. DEPARTMENT-WISE SUMMARY
# ==========================================================

doc.add_heading("5. Department-Wise HR Summary", level=1)

summary_rows = []

for department, row in department_summary.iterrows():
    summary_rows.append(
        [
            department,
            int(row["Employees"]),
            int(row["Attrition"]),
            f"{row['Attrition_Rate']:.2f}%",
            f"₹{row['Average_Income']:,.2f}",
            f"{row['Average_Tenure']:.2f}",
        ]
    )

add_table(
    [
        "Department",
        "Employees",
        "Attrition",
        "Attrition Rate",
        "Avg. Income",
        "Avg. Tenure",
    ],
    summary_rows,
)

add_paragraph(
    "The department-wise table combines employee count, attrition count, "
    "attrition percentage, average monthly income and average tenure. "
    "It provides a compact view of departmental differences and can help "
    "HR professionals decide where more detailed investigation may be useful."
)

# ==========================================================
# 11. INSIGHTS AND HR RECOMMENDATIONS
# ==========================================================

doc.add_heading("6. Key Findings and HR Recommendations", level=1)

doc.add_heading("Key Findings", level=2)

for item in [
    f"The dataset contains {total_employees} employee records across "
    f"{df['Department'].nunique()} departments.",
    f"The overall recorded attrition rate is {attrition_rate:.2f}%.",
    f"{highest_department} has the highest observed departmental attrition "
    f"rate, while {lowest_department} has the lowest.",
    f"The average employee age is {average_age:.2f} years.",
    f"The average monthly income is ₹{average_income:,.2f}.",
    f"The average recorded tenure is {average_tenure:.2f} years.",
    f"The average performance rating is {average_performance:.2f}.",
    f"The average job satisfaction rating is {average_satisfaction:.2f}.",
]:
    add_bullet(item)

doc.add_heading("Practical HR Recommendations", level=2)

for item in [
    "Review attrition patterns in departments with higher observed rates "
    "and investigate possible contributing factors using additional evidence.",
    "Conduct structured employee feedback and exit interviews to understand "
    "employee concerns rather than assuming reasons from attrition percentages.",
    "Review compensation distributions across departments while considering "
    "job responsibilities, experience and role requirements.",
    "Monitor job satisfaction and performance ratings over time using "
    "reliable, consistently collected data.",
    "Use the dashboard as an exploratory monitoring tool and refresh it "
    "when new, validated HR records become available.",
    "Before implementing policy changes, validate findings with larger "
    "and representative organizational data.",
]:
    add_bullet(item)

# ==========================================================
# 12. LIMITATIONS
# ==========================================================

doc.add_heading("7. Limitations and Data Considerations", level=1)

for item in [
    "The dataset is simulated for educational and analytical purposes. "
    "It does not represent actual employees or a real organization.",
    "The findings are descriptive and should not be interpreted as "
    "causal relationships.",
    "Department and JobRole are mapped one-to-one in this dataset, so "
    "they do not provide independent role-level comparisons.",
    "YearsAtCompany was derived from JoiningDate using a fixed reference "
    "date of 1 January 2026. It should not be interpreted as a live "
    "or longitudinal retention measure.",
    "The dataset represents a single prepared snapshot and does not "
    "establish how employee outcomes change over time.",
    "The observed departmental differences may be influenced by the "
    "dataset's simulated structure and require further investigation "
    "before real HR decisions are made.",
]:
    add_bullet(item)

# ==========================================================
# 13. CONCLUSION
# ==========================================================

doc.add_heading("8. Conclusion", level=1)

add_paragraph(
    "The Week 3 project demonstrates how a cleaned HR dataset can be "
    "converted into meaningful visual summaries and an interactive "
    "dashboard. Nine visualizations were created to examine employee "
    "distribution, attrition, age, income, tenure, performance and "
    "job satisfaction."
)

add_paragraph(
    "The dashboard provides a filterable overview of key HR metrics, "
    "while the report explains the purpose, design and interpretation "
    "of each visualization. Together, these outputs demonstrate how "
    "data visualization can support clearer communication of HR information."
)

add_paragraph(
    "The results should be treated as exploratory findings because "
    "the dataset is simulated. In a real organizational setting, "
    "additional validated data, employee feedback and appropriate "
    "statistical analysis would be needed before taking HR decisions."
)

# ==========================================================
# 14. FOOTER AND SAVE
# ==========================================================

for section in doc.sections:
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer.add_run("Week 3 – HR Data Visualization & Reporting | " "BCA Data Science")

doc.save(OUTPUT_FILE)

print("\nReport generated successfully!")
print(f"Saved at: {OUTPUT_FILE}")
print(f"Dataset records analyzed: {total_employees}")
print("Charts referenced: 9")
