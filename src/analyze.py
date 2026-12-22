from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "students.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
required = {"student_id", "department", "year", "attendance_pct",
            "study_hours_daily", "assignment_score", "final_marks", "grade"}
if required - set(df.columns):
    raise ValueError(f"Missing columns: {required - set(df.columns)}")
if df.student_id.duplicated().any() or df.isna().any().any():
    raise ValueError("Duplicate IDs or missing values found.")

print("Students analysed:", len(df))
print("Average marks:", round(df.final_marks.mean(), 2))
print("Average attendance:", round(df.attendance_pct.mean(), 2), "%")
print("Pass rate:", round((df.final_marks.ge(40).mean()) * 100, 1), "%")
print("\nDepartment summary:")
print(df.groupby("department").agg(
    students=("student_id", "count"),
    avg_marks=("final_marks", "mean"),
    avg_attendance=("attendance_pct", "mean")
).round(2))

ax = df.groupby("department").final_marks.mean().plot(kind="bar", title="Average Marks by Department")
ax.set_ylabel("Average marks")
plt.tight_layout()
plt.savefig(OUT / "department_average_marks.png", dpi=150)
plt.close()
df.to_csv(OUT / "cleaned_students.csv", index=False)
