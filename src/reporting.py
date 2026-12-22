import pandas as pd


def build_year_summary(df):
    """Summarise student count, marks and pass rate by study year."""
    return df.groupby("year").agg(
        students=("student_id", "count"),
        average_marks=("final_marks", "mean"),
        pass_rate=("final_marks", lambda values: values.ge(40).mean() * 100),
    ).round(2).sort_index()


def build_attendance_bands(df):
    """Compare outcomes across clear attendance percentage bands."""
    bands = pd.cut(
        df["attendance_pct"],
        bins=[-0.01, 60, 75, 90, 100],
        labels=["Below 60", "60-75", "75-90", "90-100"],
        include_lowest=True,
    )
    result = df.assign(attendance_band=bands).groupby(
        "attendance_band", observed=False
    ).agg(
        students=("student_id", "count"),
        average_marks=("final_marks", "mean"),
    )
    return result.round(2)


def numeric_relationships(df):
    """Return pairwise Pearson correlations for selected numeric measures."""
    columns = ["attendance_pct", "study_hours_daily", "assignment_score", "final_marks"]
    return df[columns].corr().round(3)
