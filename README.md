 <div align="center">

# ðŸ“Š HR Data Visualization & Reporting

### Interactive Dashboard Â· Data Storytelling Â· HR Analytics

Transforming HR data into meaningful visual insights through interactive dashboards, statistical summaries, and professional reporting.

<br>

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-Interactive_Charts-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557C?style=for-the-badge)
![Seaborn](https://img.shields.io/badge/Seaborn-Statistical_Graphics-4C72B0?style=for-the-badge)

<br>

**Week 3 â€“ HR Data Visualization & Reporting Project**

</div>

---

## ðŸ“– Overview

**HR Data Visualization & Reporting** is a Python-based HR analytics project that transforms a cleaned employee dataset into meaningful visualizations, an interactive dashboard, and a comprehensive analytical report.

The project uses a prepared HR dataset containing **500 employee records across six departments**.

The objective is to communicate important workforce metrics and statistical findings through clear, accessible, and interactive visual representations.

The project combines Python visualization libraries with Streamlit to help users explore employee distribution, attrition, compensation, experience, performance, and job satisfaction.

---

## âœ¨ Key Highlights

| Feature | Description |
|---|---|
| ðŸ“‚ **Dataset** | Analyzed 500 cleaned HR employee records |
| ðŸ“Š **Interactive Dashboard** | Developed a Streamlit-based HR analytics dashboard |
| ðŸŽ›ï¸ **Dynamic Filters** | Department, Gender, and Education filters |
| ðŸ“ˆ **Visualizations** | Created 9 professional static visualizations |
| ðŸ‘¥ **Workforce Analysis** | Examined employee distribution across departments |
| ðŸ“‰ **Attrition Analysis** | Compared overall and department-wise attrition rates |
| ðŸ’° **Compensation Analysis** | Analyzed monthly income distributions and departmental differences |
| ðŸ“‹ **Statistical Summary** | Presented key workforce metrics and departmental summaries |
| ðŸ“„ **Reporting** | Generated detailed Word and PDF project reports |

---

## ðŸ§­ Table of Contents

- [Project Objectives](#-project-objectives)
- [Dashboard Features](#-dashboard-features)
- [Project Workflow](#-project-workflow)
- [Key HR Metrics](#-key-hr-metrics)
- [Data Visualizations](#-data-visualizations)
- [Department-wise Analysis](#-department-wise-analysis)
- [Technology Stack](#-technology-stack)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [How to Run the Project](#-how-to-run-the-project)
- [Project Reports](#-project-reports)
- [Key Insights](#-key-insights)
- [Limitations](#-limitations)
- [Future Scope](#-future-scope)
- [Dataset Disclaimer](#-dataset-disclaimer)
- [Developer](#-developer)

---

## ðŸŽ¯ Project Objectives

The main objectives of this project are:

- Convert statistical findings into clear visual representations.
- Develop an interactive HR analytics dashboard.
- Identify workforce distribution patterns across departments.
- Analyze overall and departmental attrition rates.
- Examine employee age, experience, and compensation distributions.
- Present performance and job satisfaction metrics.
- Communicate analytical findings through a structured report.
- Support exploratory HR decision-making through data visualization.

---

## ðŸš€ Dashboard Features

The project includes an interactive dashboard developed using **Streamlit and Plotly**.

### ðŸ“Š Dashboard Preview

The dashboard provides a centralized view of important HR workforce metrics.

### Main Dashboard Sections

<details open>
<summary><strong>ðŸ“Œ 1. Workforce Overview</strong></summary>

Displays important HR performance indicators:

- Total Employees
- Average Employee Age
- Average Monthly Income
- Overall Attrition Rate

</details>

<details>
<summary><strong>ðŸ‘¥ 2. Workforce Composition</strong></summary>

Explores workforce distribution through:

- Department-wise employee distribution.
- Gender distribution.
- Employee composition across departments.

</details>

<details>
<summary><strong>ðŸ“‰ 3. Employee Attrition Analysis</strong></summary>

Examines employee attrition patterns:

- Overall attrition distribution.
- Department-wise attrition rates.
- Comparison of employee exits across departments.

</details>

<details>
<summary><strong>ðŸ“… 4. Age and Experience Analysis</strong></summary>

Provides insights into:

- Employee age distribution.
- Years-at-company distribution.
- Workforce experience patterns.

</details>

<details>
<summary><strong>ðŸ’° 5. Compensation Analysis</strong></summary>

Analyzes monthly income through:

- Income distribution.
- Department-wise salary comparison.
- Salary variation across departments.

</details>

<details>
<summary><strong>â­ 6. Performance and Job Satisfaction</strong></summary>

Explores:

- Employee performance rating distribution.
- Job satisfaction rating distribution.
- Overall rating patterns.

</details>

<details>
<summary><strong>ðŸ“‹ 7. Department Summary</strong></summary>

Provides a consolidated departmental summary containing:

- Employee count.
- Attrition count.
- Attrition percentage.
- Average monthly income.
- Average tenure.

</details>

<details>
<summary><strong>ðŸ“¥ 8. Filtered Dataset Download</strong></summary>

Users can apply dashboard filters and download the corresponding filtered HR dataset in CSV format.

</details>

### ðŸŽ›ï¸ Interactive Filters

The dashboard supports three dynamic filters:

- Department
- Gender
- Education

These filters allow users to explore workforce metrics across selected employee groups while keeping attrition as an outcome variable.

---

## âš™ï¸ Project Workflow

The project follows a structured visualization and reporting workflow:

```text
        Cleaned HR Dataset
                â”‚
                â–¼
        Dataset Preparation
                â”‚
                â–¼
       Exploratory Data Review
                â”‚
                â–¼
       Interactive Dashboard
                â”‚
                â–¼
       Static Visualizations
                â”‚
                â–¼
       HR Metrics & Analysis
                â”‚
                â–¼
        Key Insights
                â”‚
                â–¼
       HR Recommendations
                â”‚
                â–¼
       Final Project Report
          (Word & PDF)
```

---

## ðŸ“Š Key HR Metrics

The cleaned dataset contains 500 employee records.

| Metric | Result |
|---|---:|
| Total Employees | 500 |
| Total Departments | 6 |
| Average Employee Age | 40.83 years |
| Average Monthly Income | â‚¹83,908.99 |
| Average Years at Company | 4.01 years |
| Average Performance Rating | 3.16 |
| Average Job Satisfaction | 3.06 |
| Overall Attrition Rate | 49.60% |

### Employee Attrition Summary

| Attrition Status | Employees | Percentage |
|---|---:|---:|
| Yes | 248 | 49.60% |
| No | 252 | 50.40% |
| **Total** | **500** | **100%** |

---

## ðŸ“ˆ Data Visualizations

Nine visualizations were generated using Matplotlib and Seaborn.

### 1. Department Distribution

Displays the number of employees in each department.

![Department Distribution](visualizations/charts/01_department_distribution.png)

### 2. Employee Attrition Distribution

Shows the distribution of employees who left and those who remained.

![Attrition Distribution](visualizations/charts/02_attrition_distribution.png)

### 3. Department-wise Attrition Rate

Compares the attrition percentage across different departments.

![Department Attrition Rate](visualizations/charts/03_department_attrition_rate.png)

### 4. Employee Age Distribution

Displays the distribution of employee ages.

![Age Distribution](visualizations/charts/04_age_distribution.png)

### 5. Monthly Income Distribution

Examines the distribution of employee monthly income.

![Monthly Income Distribution](visualizations/charts/05_monthly_income_distribution.png)

### 6. Department-wise Income Comparison

Uses a box plot to compare monthly income distributions across departments.

![Income by Department](visualizations/charts/06_income_by_department.png)

### 7. Years at Company Distribution

Displays the distribution of recorded employee tenure.

![Tenure Distribution](visualizations/charts/07_tenure_distribution.png)

### 8. Performance Rating Distribution

Shows the distribution of employee performance ratings.

![Performance Rating](visualizations/charts/08_performance_rating.png)

### 9. Job Satisfaction Distribution

Displays employee job satisfaction rating patterns.

![Job Satisfaction](visualizations/charts/09_job_satisfaction.png)

---

## ðŸ¢ Department-wise Analysis

The dataset contains six departments with the following employee distribution:

| Department | Employees |
|---|---:|
| IT | 97 |
| HR | 94 |
| Operations | 82 |
| Sales | 82 |
| Finance | 77 |
| Marketing | 68 |
| **Total** | **500** |

### Department-wise Attrition Results

| Department | Employees | Attrition | Attrition Rate |
|---|---:|---:|---:|
| IT | 97 | 54 | 55.67% |
| Operations | 82 | 44 | 53.66% |
| Finance | 77 | 39 | 50.65% |
| HR | 94 | 45 | 47.87% |
| Sales | 82 | 38 | 46.34% |
| Marketing | 68 | 28 | 41.18% |

**Observation:** IT has the highest observed departmental attrition rate, while Marketing has the lowest in this dataset.

These differences identify areas for further investigation; they do not establish the reasons behind employee attrition.

---

## ðŸ›  Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python 3.13 |
| Data Manipulation | Pandas, NumPy |
| Interactive Dashboard | Streamlit |
| Interactive Visualization | Plotly |
| Static Visualization | Matplotlib, Seaborn |
| Report Generation | Python-docx |
| Development Environment | VS Code |
| Version Control | Git |
| Repository Hosting | GitHub |

---

## ðŸ“‚ Project Structure

```text
Week_3_HR_Data_Visualization_Reporting/
â”‚
â”œâ”€â”€ ðŸ“ assets/
â”‚
â”œâ”€â”€ ðŸ“ dashboard/
â”‚   â””â”€â”€ app.py
â”‚
â”œâ”€â”€ ðŸ“ dataset/
â”‚   â””â”€â”€ cleaned_hr_dataset.csv
â”‚
â”œâ”€â”€ ðŸ“ visualizations/
â”‚   â”œâ”€â”€ create_visualizations.py
â”‚   â”‚
â”‚   â””â”€â”€ ðŸ“ charts/
â”‚       â”œâ”€â”€ 01_department_distribution.png
â”‚       â”œâ”€â”€ 02_attrition_distribution.png
â”‚       â”œâ”€â”€ 03_department_attrition_rate.png
â”‚       â”œâ”€â”€ 04_age_distribution.png
â”‚       â”œâ”€â”€ 05_monthly_income_distribution.png
â”‚       â”œâ”€â”€ 06_income_by_department.png
â”‚       â”œâ”€â”€ 07_tenure_distribution.png
â”‚       â”œâ”€â”€ 08_performance_rating.png
â”‚       â”œâ”€â”€ 09_job_satisfaction.png
â”‚       â””â”€â”€ department_attrition_summary.csv
â”‚
â”œâ”€â”€ ðŸ“ reports/
â”‚   â”œâ”€â”€ generate_report.py
â”‚   â”œâ”€â”€ Week_3_HR_Data_Visualization_and_Reporting.docx
â”‚   â””â”€â”€ Week_3_HR_Data_Visualization_and_Reporting.pdf
â”‚
â”œâ”€â”€ .gitignore
â”œâ”€â”€ requirements.txt
â””â”€â”€ README.md
```

---

## ðŸ Getting Started

### Prerequisites

- Python 3.13
- VS Code or another Python editor
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Lakshay14ru/Week_3_HR_Data_Visualization_Reporting.git
```

### 2. Navigate to the Project Directory

```bash
cd Week_3_HR_Data_Visualization_Reporting
```

### 3. Create a Virtual Environment

```bash
py -3.13 -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Required Libraries

```bash
python -m pip install -r requirements.txt
```

---

## â–¶ï¸ How to Run the Project

Execute the following commands from the project root directory.

### Step 1 â€“ Launch the Interactive Dashboard

```bash
python -m streamlit run dashboard/app.py
```

The dashboard will open in your default web browser.

### Step 2 â€“ Generate Static Visualizations

```bash
python visualizations/create_visualizations.py
```

The nine visualizations will be saved inside:

```text
visualizations/charts/
```

### Step 3 â€“ Generate the Word Report

```bash
python reports/generate_report.py
```

The generated Word report will be saved inside:

```text
reports/
```

**Note:** The PDF report is exported separately from Microsoft Word using Save As â†’ PDF.

---

## ðŸ“„ Project Reports

The project includes a detailed report in two formats:

| Report | File |
|---|---|
| Microsoft Word Report | `Week_3_HR_Data_Visualization_and_Reporting.docx` |
| PDF Report | `Week_3_HR_Data_Visualization_and_Reporting.pdf` |

The report covers:

- Project introduction and objectives.
- Dataset overview and preparation.
- Dashboard design and methodology.
- Visualization explanations and design rationale.
- HR metrics and departmental analysis.
- Key findings and practical recommendations.
- Limitations and conclusion.

---

## ðŸ” Key Insights

The analysis highlights the following observations:

- The dataset contains 500 employee records across six departments.
- IT has the highest observed departmental attrition rate at 55.67%.
- Marketing has the lowest observed departmental attrition rate at 41.18%.
- Overall recorded attrition is 49.60%.
- Average monthly income is â‚¹83,908.99.
- Average employee age is 40.83 years.
- Average recorded tenure is 4.01 years.

These findings provide an exploratory overview of the simulated workforce and can help identify areas requiring further investigation.

---

## âš ï¸ Limitations

- The dataset is simulated and does not represent actual organizational employees.
- The analysis is descriptive and does not establish causal relationships.
- Department and JobRole are mapped one-to-one in the dataset.
- YearsAtCompany was derived from JoiningDate using a fixed reference date of 1 January 2026.
- The dataset represents a single prepared snapshot rather than longitudinal employee records.
- Departmental differences should be investigated further before making real HR policy decisions.

---

## ðŸ”® Future Scope

Potential improvements for this project include:

- Development of an advanced HR analytics dashboard.
- Additional employee attrition analysis.
- Interactive departmental comparison.
- Advanced statistical analysis of workforce factors.
- Integration of larger and more representative HR datasets.
- Automated dashboard refresh and reporting.
- Predictive HR analytics using Machine Learning.

---

## ðŸ“Œ Dataset Disclaimer

This project uses simulated HR employee data prepared for educational and analytical purposes.

The dataset does not contain actual employee records or confidential organizational information.

All observations and recommendations are based exclusively on the prepared dataset and should not be treated as conclusions about a real organization.

---

## ðŸ‘¨â€ðŸ’» Developer

<div align="center">

### Lakshay Kundariya

**BCA â€“ Data Science**

Apex University, Jaipur

<br>

**Week 3 â€“ HR Data Visualization & Reporting Project**

â­ If you find this project useful, consider giving the repository a star!

</div>

