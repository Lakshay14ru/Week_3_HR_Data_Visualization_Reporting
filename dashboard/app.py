import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="HR Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown(
    """
<style>
    .main {
        background-color: #f5f7fb;
    }

    h1, h2, h3 {
        color: #142b4a;
    }

    div[data-testid="stMetric"] {
        background-color: white;
        border: 1px solid #e3e8f0;
        padding: 18px;
        border-radius: 12px;
    }

    div[data-testid="stMetricLabel"] {
        color: #53657d;
    }

    .dashboard-note {
        background-color: #eaf2ff;
        padding: 14px;
        border-radius: 8px;
        color: #243b53;
        font-size: 14px;
    }
</style>
""",
    unsafe_allow_html=True,
)

# --------------------------------------------------
# LOAD DATASET
# --------------------------------------------------


@st.cache_data
def load_data():
    df = pd.read_csv("dataset/cleaned_hr_dataset.csv")
    df["JoiningDate"] = pd.to_datetime(df["JoiningDate"], errors="coerce")
    return df


try:
    df = load_data()
except FileNotFoundError:
    st.error(
        "Dataset not found. Please ensure " "dataset/cleaned_hr_dataset.csv exists."
    )
    st.stop()

# --------------------------------------------------
# DASHBOARD HEADER
# --------------------------------------------------

st.title("📊 HR Analytics Dashboard")
st.markdown("### Workforce Insights | Data Visualization & Reporting")

st.markdown("""
Explore workforce composition, compensation, employee
attrition, performance and job satisfaction through
interactive visualizations.
""")

st.divider()

# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("🔎 Dashboard Filters")
st.sidebar.caption("Select values to filter the analysis.")

departments = sorted(df["Department"].dropna().unique())
genders = sorted(df["Gender"].dropna().unique())
educations = sorted(df["Education"].dropna().unique())


selected_departments = st.sidebar.multiselect(
    "Department", departments, default=departments
)

selected_genders = st.sidebar.multiselect("Gender", genders, default=genders)

selected_educations = st.sidebar.multiselect(
    "Education", educations, default=educations
)


# --------------------------------------------------
# APPLY FILTERS
# --------------------------------------------------

filtered_df = df[
    df["Department"].isin(selected_departments)
    & df["Gender"].isin(selected_genders)
    & df["Education"].isin(selected_educations)
].copy()

st.sidebar.divider()
st.sidebar.metric("Filtered Employees", len(filtered_df))
st.sidebar.caption(f"Original dataset: {len(df)} employees")

# --------------------------------------------------
# HANDLE EMPTY FILTER RESULTS
# --------------------------------------------------

if filtered_df.empty:
    st.warning(
        "No employees match the selected filters. "
        "Please change your filter selections."
    )
    st.stop()

# --------------------------------------------------
# KPI SECTION
# --------------------------------------------------

st.subheader("Workforce Overview")

total_employees = len(filtered_df)
average_age = filtered_df["Age"].mean()
average_salary = filtered_df["MonthlyIncome"].mean()
average_tenure = filtered_df["YearsAtCompany"].mean()

attrition_count = filtered_df["Attrition"].eq("Yes").sum()

attrition_rate = attrition_count / total_employees * 100

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Employees", f"{total_employees:,}")

col2.metric("Average Age", f"{average_age:.1f} years")

col3.metric("Average Monthly Income", f"₹{average_salary:,.0f}")

col4.metric("Attrition Rate", f"{attrition_rate:.1f}%")

st.divider()

# --------------------------------------------------
# WORKFORCE DISTRIBUTION
# --------------------------------------------------

st.subheader("Workforce Composition")

col1, col2 = st.columns(2)

with col1:
    department_data = (
        filtered_df["Department"]
        .value_counts()
        .rename_axis("Department")
        .reset_index(name="Employees")
    )

    fig_department = px.bar(
        department_data,
        x="Department",
        y="Employees",
        color="Employees",
        color_continuous_scale="Blues",
        text="Employees",
        title="Employee Distribution by Department",
    )

    fig_department.update_layout(
        xaxis_title="Department",
        yaxis_title="Number of Employees",
        coloraxis_showscale=False,
    )

    st.plotly_chart(fig_department, use_container_width=True)

with col2:
    gender_data = (
        filtered_df["Gender"]
        .value_counts()
        .rename_axis("Gender")
        .reset_index(name="Employees")
    )

    fig_gender = px.pie(
        gender_data,
        names="Gender",
        values="Employees",
        hole=0.48,
        title="Gender Distribution",
        color_discrete_sequence=px.colors.qualitative.Set2,
    )

    fig_gender.update_traces(textposition="inside", textinfo="percent+label")

    st.plotly_chart(fig_gender, use_container_width=True)

# --------------------------------------------------
# ATTRITION ANALYSIS
# --------------------------------------------------

st.divider()
st.subheader("Employee Attrition Analysis")

col1, col2 = st.columns(2)

with col1:
    attrition_data = (
        filtered_df["Attrition"]
        .value_counts()
        .rename_axis("Attrition")
        .reset_index(name="Employees")
    )

    fig_attrition = px.pie(
        attrition_data,
        names="Attrition",
        values="Employees",
        hole=0.48,
        title="Employee Attrition Distribution",
        color="Attrition",
        color_discrete_map={"Yes": "#e76f51", "No": "#2a9d8f"},
    )

    fig_attrition.update_traces(textposition="inside", textinfo="percent+label")

    st.plotly_chart(fig_attrition, use_container_width=True)

with col2:
    department_attrition = (
        filtered_df.groupby("Department")
        .agg(
            Total_Employees=("EmployeeID", "count"),
            Attrition_Count=("Attrition", lambda x: (x == "Yes").sum()),
        )
        .reset_index()
    )

    department_attrition["Attrition_Rate"] = (
        department_attrition["Attrition_Count"]
        / department_attrition["Total_Employees"]
        * 100
    )

    fig_attrition_dept = px.bar(
        department_attrition,
        x="Department",
        y="Attrition_Rate",
        text=department_attrition["Attrition_Rate"].map(lambda x: f"{x:.1f}%"),
        title="Attrition Rate by Department",
        color="Attrition_Rate",
        color_continuous_scale="Reds",
    )

    fig_attrition_dept.update_layout(
        xaxis_title="Department",
        yaxis_title="Attrition Rate (%)",
        coloraxis_showscale=False,
    )

    st.plotly_chart(fig_attrition_dept, use_container_width=True)

# --------------------------------------------------
# AGE AND TENURE ANALYSIS
# --------------------------------------------------

st.divider()
st.subheader("Age and Experience Analysis")

col1, col2 = st.columns(2)

with col1:
    fig_age = px.histogram(
        filtered_df,
        x="Age",
        nbins=20,
        title="Employee Age Distribution",
        color_discrete_sequence=["#457b9d"],
    )

    fig_age.update_layout(xaxis_title="Age (Years)", yaxis_title="Number of Employees")

    st.plotly_chart(fig_age, use_container_width=True)

with col2:
    fig_tenure = px.histogram(
        filtered_df,
        x="YearsAtCompany",
        nbins=15,
        title="Years at Company Distribution",
        color_discrete_sequence=["#6a8caf"],
    )

    fig_tenure.update_layout(
        xaxis_title="Years at Company", yaxis_title="Number of Employees"
    )

    st.plotly_chart(fig_tenure, use_container_width=True)

# --------------------------------------------------
# COMPENSATION ANALYSIS
# --------------------------------------------------

st.divider()
st.subheader("Compensation Analysis")

fig_salary = px.box(
    filtered_df,
    x="Department",
    y="MonthlyIncome",
    color="Department",
    points="outliers",
    title="Monthly Income Distribution by Department",
)

fig_salary.update_layout(
    xaxis_title="Department", yaxis_title="Monthly Income (₹)", showlegend=False
)

st.plotly_chart(fig_salary, use_container_width=True)

# --------------------------------------------------
# PERFORMANCE AND SATISFACTION
# --------------------------------------------------

st.divider()
st.subheader("Performance and Job Satisfaction")

col1, col2 = st.columns(2)

with col1:
    performance_data = (
        filtered_df["PerformanceRating"]
        .value_counts()
        .sort_index()
        .rename_axis("Rating")
        .reset_index(name="Employees")
    )

    fig_performance = px.bar(
        performance_data,
        x="Rating",
        y="Employees",
        text="Employees",
        title="Performance Rating Distribution",
        color="Rating",
        color_continuous_scale="Teal",
    )

    fig_performance.update_layout(
        xaxis_title="Performance Rating",
        yaxis_title="Number of Employees",
        coloraxis_showscale=False,
    )

    st.plotly_chart(fig_performance, use_container_width=True)

with col2:
    satisfaction_data = (
        filtered_df["JobSatisfaction"]
        .value_counts()
        .sort_index()
        .rename_axis("Satisfaction")
        .reset_index(name="Employees")
    )

    fig_satisfaction = px.bar(
        satisfaction_data,
        x="Satisfaction",
        y="Employees",
        text="Employees",
        title="Job Satisfaction Distribution",
        color="Satisfaction",
        color_continuous_scale="Blues",
    )

    fig_satisfaction.update_layout(
        xaxis_title="Job Satisfaction Rating",
        yaxis_title="Number of Employees",
        coloraxis_showscale=False,
    )

    st.plotly_chart(fig_satisfaction, use_container_width=True)

# --------------------------------------------------
# SUMMARY TABLE
# --------------------------------------------------

st.divider()
st.subheader("Department Summary")

summary = (
    filtered_df.groupby("Department")
    .agg(
        Employees=("EmployeeID", "count"),
        Average_Age=("Age", "mean"),
        Average_Income=("MonthlyIncome", "mean"),
        Average_Tenure=("YearsAtCompany", "mean"),
        Attrition_Count=("Attrition", lambda x: (x == "Yes").sum()),
    )
    .reset_index()
)

summary["Average_Age"] = summary["Average_Age"].round(2)
summary["Average_Income"] = summary["Average_Income"].round(2)
summary["Average_Tenure"] = summary["Average_Tenure"].round(2)

summary["Attrition_Rate_Percent"] = (
    summary["Attrition_Count"] / summary["Employees"] * 100
).round(2)

st.dataframe(summary, use_container_width=True, hide_index=True)

# --------------------------------------------------
# DOWNLOAD FILTERED DATA
# --------------------------------------------------

st.subheader("Download Filtered Data")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Filtered Dataset (CSV)",
    data=csv_data,
    file_name="filtered_hr_dataset.csv",
    mime="text/csv",
)

# --------------------------------------------------
# INTERPRETATION AND DISCLAIMER
# --------------------------------------------------

st.divider()

st.subheader("Understanding the Dashboard")

st.markdown("""
- **Workforce Composition:** Shows how employees are distributed
  across departments and gender categories.
- **Attrition Analysis:** Shows the proportion of employees
  marked as having left and compares department-level rates.
- **Age and Experience:** Describes the distribution of employee
  ages and recorded company tenure.
- **Compensation:** Compares monthly income distributions
  across departments.
- **Performance and Satisfaction:** Summarizes employee ratings
  in the dataset.
""")

st.markdown(
    """
<div class="dashboard-note">
<b>Dataset Disclaimer:</b> This dashboard uses simulated HR
employee data for educational purposes. The results describe
this dataset only and should not be treated as evidence about
real employees or organizations. Department and JobRole are
one-to-one in this dataset. YearsAtCompany is derived from
JoiningDate and does not represent a longitudinal retention study.
</div>
""",
    unsafe_allow_html=True,
)

st.caption("HR Analytics Dashboard | Week 3: Data Visualization & Reporting")
