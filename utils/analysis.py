
import pandas as pd


def load_employee_data(file):
    """Load and validate employee CSV data."""

    try:
        df = pd.read_csv(file)

        required_columns = [
            "EmployeeID",
            "Name",
            "Department",
            "Age",
            "Gender",
            "Salary",
            "Experience",
            "JoiningDate"
        ]

        missing = [
            col for col in required_columns
            if col not in df.columns
        ]

        if missing:
            raise ValueError(
                f"Missing columns: {', '.join(missing)}"
            )

        df["Salary"] = pd.to_numeric(
            df["Salary"], errors="coerce"
        )

        df["Age"] = pd.to_numeric(
            df["Age"], errors="coerce"
        )

        df["Experience"] = pd.to_numeric(
            df["Experience"], errors="coerce"
        )

        df["JoiningDate"] = pd.to_datetime(
            df["JoiningDate"], errors="coerce"
        )

        df = df.dropna(
            subset=[
                "EmployeeID",
                "Name",
                "Department",
                "Salary"
            ]
        )

        return df

    except Exception as error:
        raise ValueError(
            f"Unable to load dataset: {error}"
        )


def get_summary(df):
    return {
        "total_employees": len(df),
        "average_salary": df["Salary"].mean(),
        "highest_salary": df["Salary"].max(),
        "lowest_salary": df["Salary"].min(),
        "total_departments": df["Department"].nunique()
    }


def get_department_count(df):
    return (
        df.groupby("Department")
        .size()
        .reset_index(name="Employee Count")
    )


def filter_employees(df, min_salary):
    return df[
        df["Salary"] > min_salary
    ].copy()
