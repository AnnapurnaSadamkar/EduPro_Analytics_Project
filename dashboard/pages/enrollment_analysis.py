import streamlit as st
import pandas as pd
import os

st.title("📈 Enrollment Analysis")

# =========================
# FILE PATH
# =========================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

file_path = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "merged_data.csv"
)

# =========================
# LOAD DATA
# =========================

df = pd.read_csv(file_path)

# =========================
# ENROLLMENT BY TEACHER
# =========================

teacher_enrollments = (
    df.groupby(["TeacherName", "TeacherRating"])
    .size()
    .reset_index(name="Enrollments")
    .sort_values(by="Enrollments", ascending=False)
)

# =========================
# TOP 10 TEACHERS
# =========================

st.subheader("🏆 Top 10 Teachers by Enrollments")

st.dataframe(teacher_enrollments.head(10))

# =========================
# BAR CHART
# =========================

st.subheader("📊 Enrollment Distribution")

chart_data = teacher_enrollments.head(10).set_index("TeacherName")

st.bar_chart(chart_data["Enrollments"])

# =========================
# INSIGHTS
# =========================

st.subheader("📌 Key Insights")

top_teacher = teacher_enrollments.iloc[0]

st.write(
    f"""
    • Highest enrolled instructor: **{top_teacher['TeacherName']}**

    • Total enrollments: **{top_teacher['Enrollments']}**

    • Teacher rating: **{top_teacher['TeacherRating']}**

    • Higher-rated instructors tend to attract significantly more enrollments.
    """
)
