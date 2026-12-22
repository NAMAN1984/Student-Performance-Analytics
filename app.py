from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Student Performance Analytics", page_icon="📊", layout="wide")
st.title("Student Performance Analytics")
st.caption("Sample analysis of attendance, study habits and academic outcomes.")
df = pd.read_csv(Path(__file__).parent / "data" / "students.csv")

departments = st.sidebar.multiselect("Department", sorted(df.department.unique()), default=sorted(df.department.unique()))
years = st.sidebar.multiselect("Year", sorted(df.year.unique()), default=sorted(df.year.unique()))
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
st.subheader("Student records")
st.dataframe(view, use_container_width=True, hide_index=True)
