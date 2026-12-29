import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

from utils.analysis import (
    load_employee_data,
    get_summary,
    get_department_count,
    filter_employees
)

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Employee Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: #f4f7fc;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

/*
   IMPORTANT:
   Do not set a fixed width or min-width on stSidebar.
   Streamlit manages the sidebar width and collapse animation.
*/

/* Sidebar appearance */
[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] label {
    color: #f8fafc !important;
}

[data-testid="stSidebar"] p {
    color: #cbd5e1 !important;
}

[data-testid="stSidebar"] [data-testid="stFileUploader"] {
    background-color: #1f2937;
    border: 1px solid #374151;
    border-radius: 12px;
    padding: 12px;
}

[data-testid="stSidebar"] [data-testid="stAlert"] {
    background-color: #dbeafe !important;
    border: 1px solid #bfdbfe !important;
    border-radius: 12px;
}

[data-testid="stSidebar"] [data-testid="stAlert"] p {
    color: #1e3a8a !important;
    font-weight: 500;
}

[data-testid="stSidebar"] [data-testid="stAlert"] svg {
    fill: #1d4ed8 !important;
}

/* Headings */
h1, h2, h3 {
    color: #172554 !important;
    font-weight: 700;
}

/* KPI cards */
[data-testid="stMetric"] {
    background: #ffffff !important;
    border: 1px solid #e2e8f0 !important;
    border-radius: 16px !important;
    padding: 22px !important;
    min-width: 0 !important;
    box-shadow: 0 4px 14px rgba(15, 23, 42, 0.05);
    transition: all 0.25s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-3px);
    border-color: #93c5fd !important;
    box-shadow: 0 8px 22px rgba(37, 99, 235, 0.12);
}

[data-testid="stMetricLabel"] {
    color: #64748b !important;
    font-size: 14px !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: #1d4ed8 !important;
    font-size: clamp(1.25rem, 2vw, 1.8rem) !important;
    font-weight: 750 !important;
    white-space: normal !important;
    overflow-wrap: anywhere !important;
}

/* Input fields */
.stTextInput input,
.stNumberInput input {
    border-radius: 9px;
    border: 1px solid #cbd5e1;
}

/* Buttons */
.stButton button,
.stDownloadButton button {
    background-color: #2563eb;
    color: #ffffff;
    border: none;
    border-radius: 9px;
    padding: 10px 18px;
    font-weight: 600;
    transition: 0.2s ease;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background-color: #1d4ed8;
    color: #ffffff;
    border: none;
}

/* Department filter tags */
[data-baseweb="tag"] {
    background-color: #2563eb !important;
    border-radius: 8px !important;
    border: none !important;
}

[data-baseweb="tag"] span {
    color: #ffffff !important;
}

[data-baseweb="tag"] svg {
    fill: #ffffff !important;
}

/* Filter dropdown */
[data-baseweb="select"] > div {
    border-radius: 10px !important;
    border-color: #cbd5e1 !important;
    background-color: #ffffff !important;
}

/* Data table */
[data-testid="stDataFrame"] {
    background-color: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 8px;
}

/* Plotly chart containers */
[data-testid="stPlotlyChart"] {
    background-color: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 8px;
    box-shadow: 0 3px 12px rgba(15, 23, 42, 0.04);
}

/* Dividers and captions */
hr {
    border-color: #dbe3ef;
}

.stCaption {
    color: #64748b;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

st.sidebar.title("📊 Employee Analytics")
st.sidebar.caption("Smart Workforce Dashboard")
st.sidebar.divider()

st.sidebar.subheader("Upload Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Upload Employee CSV",
    type=["csv"]
)

st.sidebar.info(
    "Upload your employee dataset or use the default sample data."
)

st.sidebar.divider()
st.sidebar.caption("Employee Analytics Dashboard | Week 4 Project")


# ---------------- LOAD DATA ----------------

default_file = Path(__file__).parent / "employee_data.csv"

try:
    if uploaded_file is not None:
        df = load_employee_data(uploaded_file)
        data_source = "Uploaded Dataset"
    else:
        df = load_employee_data(default_file)
        data_source = "Sample Dataset"

    if df.empty:
        st.error("No valid employee records found in the dataset.")
        st.stop()

except Exception as error:
    st.error(f"Error loading dataset: {error}")
    st.stop()


# ---------------- HEADER ----------------

st.title("Employee Analytics Dashboard")

st.markdown(
    "Analyze employee information, salary distribution "
    "and department performance in one place."
)

st.caption(f"Data Source: {data_source}")
st.divider()


# ---------------- KPI CARDS ----------------

summary = get_summary(df)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Employees",
        f"{summary['total_employees']:,}"
    )

with col2:
    st.metric(
        "Average Salary",
        f"₹{summary['average_salary']:,.0f}"
    )

with col3:
    st.metric(
        "Highest Salary",
        f"₹{summary['highest_salary']:,.0f}"
    )

with col4:
    st.metric(
        "Departments",
        summary["total_departments"]
    )

st.divider()


# ---------------- FILTER SECTION ----------------

st.subheader("Filter Employee Data")

filter_col1, filter_col2 = st.columns(2)

with filter_col1:
    min_salary = st.slider(
        "Minimum Salary Threshold (₹)",
        min_value=0,
        max_value=int(df["Salary"].max()),
        value=0,
        step=1000
    )

with filter_col2:
    departments = sorted(
        df["Department"].dropna().unique().tolist()
    )

    selected_departments = st.multiselect(
        "Select Departments",
        departments,
        default=departments
    )

search_name = st.text_input(
    "Search Employee by Name",
    placeholder="Enter employee name..."
)


# ---------------- APPLY FILTERS ----------------

filtered_df = filter_employees(df, min_salary)

filtered_df = filtered_df[
    filtered_df["Department"].isin(selected_departments)
]

if search_name.strip():
    filtered_df = filtered_df[
        filtered_df["Name"].str.contains(
            search_name.strip(),
            case=False,
            na=False
        )
    ]

st.caption(f"Showing {len(filtered_df)} of {len(df)} employees")
st.divider()


# ---------------- CHARTS ----------------

st.subheader("Employee Data Visualization")

if filtered_df.empty:
    st.warning(
        "No employees match the selected filters. "
        "Please change the salary, department, or name filters."
    )
else:
    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        department_data = get_department_count(filtered_df)

        fig_department = px.bar(
            department_data,
            x="Department",
            y="Employee Count",
            title="Employees by Department",
            color="Department",
            text="Employee Count",
            template="plotly_white",
            color_discrete_sequence=px.colors.qualitative.Set2
        )

        fig_department.update_layout(
            showlegend=False,
            xaxis_title="Department",
            yaxis_title="Number of Employees",
            title_font_size=17,
            margin=dict(l=20, r=20, t=55, b=20),
            paper_bgcolor="white",
            plot_bgcolor="white"
        )

        st.plotly_chart(
            fig_department,
            use_container_width=True
        )

    with chart_col2:
        fig_salary = px.histogram(
            filtered_df,
            x="Salary",
            nbins=10,
            title="Salary Distribution",
            color_discrete_sequence=["#2563eb"],
            template="plotly_white"
        )

        fig_salary.update_layout(
            xaxis_title="Salary (₹)",
            yaxis_title="Number of Employees",
            title_font_size=17,
            margin=dict(l=20, r=20, t=55, b=20),
            paper_bgcolor="white",
            plot_bgcolor="white"
        )

        st.plotly_chart(
            fig_salary,
            use_container_width=True
        )

    # ---------------- ADDITIONAL CHARTS ----------------

    chart_col3, chart_col4 = st.columns(2)

    with chart_col3:
        gender_data = (
            filtered_df["Gender"]
            .value_counts()
            .reset_index()
        )

        gender_data.columns = ["Gender", "Count"]

        if not gender_data.empty:
            fig_gender = px.pie(
                gender_data,
                names="Gender",
                values="Count",
                title="Gender Distribution",
                hole=0.4,
                color_discrete_sequence=["#2563eb", "#38bdf8"]
            )

            fig_gender.update_layout(
                title_font_size=17,
                margin=dict(l=20, r=20, t=55, b=20),
                paper_bgcolor="white"
            )

            st.plotly_chart(
                fig_gender,
                use_container_width=True
            )

    with chart_col4:
        department_salary = (
            filtered_df.groupby("Department")["Salary"]
            .mean()
            .reset_index()
        )

        department_salary.columns = [
            "Department", "Average Salary"
        ]

        fig_avg_salary = px.bar(
            department_salary,
            x="Department",
            y="Average Salary",
            title="Average Salary by Department",
            color="Department",
            template="plotly_white",
            color_discrete_sequence=px.colors.qualitative.Set2
        )

        fig_avg_salary.update_layout(
            showlegend=False,
            yaxis_title="Average Salary (₹)",
            title_font_size=17,
            margin=dict(l=20, r=20, t=55, b=20),
            paper_bgcolor="white",
            plot_bgcolor="white"
        )

        st.plotly_chart(
            fig_avg_salary,
            use_container_width=True
        )


# ---------------- EMPLOYEE TABLE ----------------

st.divider()
st.subheader("Employee Records")

display_columns = [
    "EmployeeID",
    "Name",
    "Department",
    "Age",
    "Gender",
    "Salary",
    "Experience",
    "JoiningDate"
]

if filtered_df.empty:
    st.info("No employee records to display.")
else:
    display_df = filtered_df[display_columns].copy()

    if "JoiningDate" in display_df.columns:
        display_df["JoiningDate"] = pd.to_datetime(
            display_df["JoiningDate"],
            errors="coerce"
        ).dt.strftime("%Y-%m-%d")

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True
    )


# ---------------- CSV EXPORT ----------------

st.subheader("Export Employee Data")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Filtered Employee Data",
    data=csv_data,
    file_name="filtered_employee_data.csv",
    mime="text/csv",
    disabled=filtered_df.empty
)

st.divider()


# ---------------- FOOTER ----------------

st.markdown(
    """
    <div style="
        text-align: center;
        color: #64748b;
        padding: 12px 0;
        font-size: 14px;
    ">
        Employee Analytics – Smart Workforce Dashboard<br>
        Python Programming | Week 4 Capstone Project
    </div>
    """,
    unsafe_allow_html=True
)
