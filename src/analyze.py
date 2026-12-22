from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "students.csv"
OUT = ROOT / "outputs"
REQUIRED_COLUMNS = {
    "student_id", "department", "year", "attendance_pct",
    "study_hours_daily", "assignment_score", "final_marks", "grade",
}
NUMERIC_RANGES = {
    "attendance_pct": (0, 100),
    "study_hours_daily": (0, 24),
    "assignment_score": (0, 100),
    "final_marks": (0, 100),
}


def load_and_validate_data(file_path=DATA):
    """Load student records and reject incomplete or out-of-range data."""
    df = pd.read_csv(file_path)
    missing_columns = REQUIRED_COLUMNS - set(df.columns)
    if missing_columns:
        raise ValueError(f"Missing columns: {sorted(missing_columns)}")
    if df.empty:
        raise ValueError("The student dataset is empty.")
    if df["student_id"].isna().any() or df["student_id"].duplicated().any():
        raise ValueError("Student IDs must be present and unique.")
    if df[list(REQUIRED_COLUMNS)].isna().any().any():
        raise ValueError("The dataset contains missing required values.")

    for column, (minimum, maximum) in NUMERIC_RANGES.items():
        values = pd.to_numeric(df[column], errors="coerce")
        if values.isna().any():
            raise ValueError(f"{column} must contain numeric values.")
        if not values.between(minimum, maximum).all():
            raise ValueError(f"{column} must be between {minimum} and {maximum}.")
        df[column] = values

    years = pd.to_numeric(df["year"], errors="coerce")
    if years.isna().any() or not years.between(1, 6).all():
        raise ValueError("Year must be a whole number between 1 and 6.")
    if not (years % 1 == 0).all():
        raise ValueError("Year values must be whole numbers.")
    df["year"] = years.astype(int)
    return df


def build_department_summary(df):
    """Return one row per department with useful performance metrics."""
    return df.groupby("department").agg(
        students=("student_id", "count"),
        avg_marks=("final_marks", "mean"),
        avg_attendance=("attendance_pct", "mean"),
        pass_rate=("final_marks", lambda marks: marks.ge(40).mean() * 100),
    ).round(2).sort_values("avg_marks", ascending=False)


def main():
    OUT.mkdir(exist_ok=True)
    df = load_and_validate_data()

    print("Students analysed:", len(df))
    print("Average marks:", round(df.final_marks.mean(), 2))
    print("Average attendance:", round(df.attendance_pct.mean(), 2), "%")
    print("Pass rate:", round(df.final_marks.ge(40).mean() * 100, 1), "%")
    print("\nDepartment summary:")
    print(build_department_summary(df))

    ax = df.groupby("department").final_marks.mean().plot(
        kind="bar", title="Average Marks by Department"
    )
    ax.set_ylabel("Average marks")
    plt.tight_layout()
    plt.savefig(OUT / "department_average_marks.png", dpi=150)
    plt.close()
    df.to_csv(OUT / "cleaned_students.csv", index=False)


if __name__ == "__main__":
    main()
