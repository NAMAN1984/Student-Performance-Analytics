from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Student Performance Analytics", page_icon="📊", layout="wide")
st.title("Student Performance Analytics")
st.caption("Sample analysis of attendance, study habits and academic outcomes.")

DATA_PATH = Path(__file__).parent / "data" / "students.csv"
REQUIRED_COLUMNS = {
    "student_id", "department", "year", "attendance_pct",
    "study_hours_daily", "assignment_score", "final_marks", "grade",
}


@st.cache_data
def load_data(path):
    df = pd.read_csv(path)
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing columns: {', '.join(sorted(missing))}")
    if df.empty:
        raise ValueError("The dataset contains no student records.")
    if df["student_id"].isna().any() or df["student_id"].duplicated().any():
        raise ValueError("Student IDs must be present and unique.")
    if df[list(REQUIRED_COLUMNS)].isna().any().any():
        raise ValueError("The dataset contains missing required values.")
    for column in ("attendance_pct", "assignment_score", "final_marks"):
        df[column] = pd.to_numeric(df[column], errors="coerce")
        if df[column].isna().any() or not df[column].between(0, 100).all():
            raise ValueError(f"{column} must contain values from 0 to 100.")

    df["study_hours_daily"] = pd.to_numeric(df["study_hours_daily"], errors="coerce")
    if df["study_hours_daily"].isna().any() or not df["study_hours_daily"].between(0, 24).all():
        raise ValueError("study_hours_daily must contain values from 0 to 24.")

    years = pd.to_numeric(df["year"], errors="coerce")
    if years.isna().any() or not years.between(1, 6).all() or not (years % 1 == 0).all():
        raise ValueError("Year must be a whole number from 1 to 6.")
    df["year"] = years.astype(int)
    return df


try:
    df = load_data(DATA_PATH)
except (OSError, ValueError, pd.errors.ParserError) as error:
    st.error(f"Unable to load student data: {error}")
    st.stop()

departments = st.sidebar.multiselect(
    "Department", sorted(df.department.unique()), default=sorted(df.department.unique())
)
years = st.sidebar.multiselect(
    "Year", sorted(df.year.unique()), default=sorted(df.year.unique())
)
view = df[df.department.isin(departments) & df.year.isin(years)]
if view.empty:
    st.warning("No records match the selected filters.")
    st.stop()

a, b, c, d = st.columns(4)
a.metric("Students", len(view))
b.metric("Average marks", f"{view.final_marks.mean():.1f}/100")
c.metric("Attendance", f"{view.attendance_pct.mean():.1f}%")
d.metric("Pass rate", f"{view.final_marks.ge(40).mean()*100:.1f}%")

left, right = st.columns(2)
with left:
    st.subheader("Average marks by department")
    st.bar_chart(view.groupby("department").final_marks.mean())
with right:
    st.subheader("Grade distribution")
    st.bar_chart(view.grade.value_counts().sort_index())

st.subheader("Attendance vs marks")
st.scatter_chart(view, x="attendance_pct", y="final_marks", color="department")
st.subheader("Study hours vs marks")
st.scatter_chart(view, x="study_hours_daily", y="final_marks", color="department")
st.subheader("Student records")
st.dataframe(view, use_container_width=True, hide_index=True)
st.download_button(
    "Download filtered records",
    data=view.to_csv(index=False).encode("utf-8"),
    file_name="filtered_student_records.csv",
    mime="text/csv",
)
