# Employee Analytics – Smart Workforce Dashboard

### Week 4 Capstone Project | Python Programming Internship
A data-driven Employee Analytics Dashboard developed using Python, Streamlit, Pandas, and Plotly. This application helps analyze employee information, understand workforce distribution, visualize salary trends, and generate useful insights through an interactive dashboard.

---

## Project Overview
The **Employee Analytics – Smart Workforce Dashboard** is a web-based application designed to simplify employee data analysis.
The application allows users to upload employee datasets in CSV format or use the provided sample dataset. It processes employee information and presents meaningful insights through KPI cards, interactive charts, filtering options, and downloadable reports.
This project was developed as the final capstone assignment of the **4-Week Python Programming Internship at Skillnexis**.

---

## Project Objectives
- Analyze employee information using Python and Pandas.
- Calculate important workforce statistics.
- Understand employee distribution across departments.
- Analyze salary distribution and department-wise salary trends.
- Implement interactive employee filtering and searching.
- Visualize workforce data using charts.
- Export filtered employee records into CSV format.
- Develop a complete, user-friendly analytics dashboard.

---

## Key Features
### 1. Employee Dataset Management
- Upload employee datasets in CSV format.
- Use the default sample employee dataset.
- Validate uploaded datasets and required columns.
- Handle invalid or missing employee records.

### 2. Workforce KPI Dashboard
Displays important workforce statistics:

- Total Number of Employees
- Average Employee Salary
- Highest Employee Salary
- Total Number of Departments
- Average Employee Experience
- Average Employee Age

### 3. Employee Filtering and Search
- Filter employees using a minimum salary threshold.
- Select specific departments.
- Search employees by name.
- View filtered employee records dynamically.

### 4. Interactive Data Visualizations

The dashboard provides the following visualizations:

- **Employees by Department:** Displays employee distribution across departments.
- **Salary Distribution:** Shows the distribution of employee salaries.
- **Gender Distribution:** Represents the gender composition of the workforce.
- **Average Salary by Department:** Compares average salaries across departments.

### 5. Workforce Insights
Automatically identifies useful workforce information, including:

- Department with the highest number of employees.
- Highest-paid employee and their department.

### 6. Employee Records
- Displays employee information in a structured table.
- Shows employee ID, name, department, age, gender, salary, experience, and joining date.
- Updates records according to selected filters.

### 7. CSV Export
- Download filtered employee records.
- Generate CSV reports for further analysis.

### 8. User Interface
- Professional dashboard layout.
- Custom CSS styling.
- Navy blue and white colour theme.
- Styled KPI cards and visualizations.
- Expandable sidebar.
- Responsive wide-screen layout.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application and dashboard development |
| Pandas | Data processing and analysis |
| Plotly Express | Interactive data visualizations |
| CSS | Dashboard styling |
| CSV | Employee dataset storage and export |
| Git & GitHub | Version control and project management |

---

## Project Structure

```text
Employee_Data_Analysis_Report/
│
├── app.py
├── employee_data.csv
├── requirements.txt
├── README.md
│
└── utils/
    ├── __init__.py
    └── analysis.py
```

### File Description

- `app.py` – Main Streamlit application containing the dashboard, filters, visualizations, and export functionality.
- `employee_data.csv` – Default sample employee dataset.
- `requirements.txt` – Contains the required Python libraries.
- `utils/analysis.py` – Contains functions for loading, validating, summarizing, and filtering employee data.
- `utils/__init__.py` – Initializes the utility package.
- `README.md` – Project documentation and setup instructions.

---

## Installation and Setup

### Prerequisites

Make sure you have the following installed:

- Python 3.10 or above
- pip (Python Package Manager)
- VS Code or PyCharm
- Git (optional)

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
```

### Step 2: Navigate to the Project Directory

```bash
cd Employee_Data_Analysis_Report
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python -m streamlit run app.py
```

### Step 5: Open the Dashboard

Open the following URL in your browser:

```text
http://localhost:8501
```

The Employee Analytics Dashboard will now be accessible locally.

---

## Dataset Information

The application uses an employee dataset containing the following fields:

| Column | Description |
|---|---|
| EmployeeID | Unique employee identification number |
| Name | Employee name |
| Department | Employee department |
| Age | Employee age |
| Gender | Employee gender |
| Salary | Employee salary |
| Experience | Years of professional experience |
| JoiningDate | Employee joining date |

Users can upload their own CSV files, provided they contain the required columns.

---

## Expected Outcomes

Through this project, users can:
- Understand overall workforce statistics.
- Identify department-wise employee distribution.
- Compare salary trends across departments.
- Explore employee demographics.
- Search and filter employee information efficiently.
- Generate downloadable employee reports.
- Make data-driven workforce observations.

---

## Internship Details

**Internship:** Python Programming Internship  
**Organization:** Skillnexis  
**Duration:** 4 Weeks  
**Project:** Employee Analytics – Smart Workforce Dashboard  
**Assignment:** Week 4 – Final Capstone Project

This project represents the practical application of Python programming concepts and data-handling techniques developed throughout the four-week internship.

---

## Acknowledgement

I would like to express my sincere gratitude to **Skillnexis** for providing me with the opportunity to participate in this 4-week Python Programming Internship.
This internship has been a valuable learning experience, allowing me to strengthen my Python programming knowledge, improve my problem-solving abilities, and gain practical exposure to real-world development concepts.
Throughout these four weeks, I had the opportunity to work on programming assignments, explore different Python libraries, and develop practical projects that helped me understand how theoretical concepts can be applied to real-world problems.
I am especially thankful to the Skillnexis team, mentors, and everyone involved in organizing this internship for their guidance, support, and learning resources.
Completing this final capstone project has been a rewarding experience, and I look forward to applying the knowledge and skills gained during this internship to future projects.

**Thank you, Skillnexis, for this wonderful learning opportunity!**

---

LinkedIn: [Ansh Singh](https://linkedin.com/in/ansh-singh-974bab348)

---

*Developed with Python as part of the Skillnexis 4-Week Python Programming Internship – Week 4 Capstone Project.*
