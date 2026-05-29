import streamlit as st
import pandas as pd
import os

st.title("📚 Course Analysis")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

file_path = os.path.join(
    BASE_DIR,
    "data",
    "raw",
    "EduPro_Online_Platform.xlsx"
)

courses = pd.read_excel(file_path, sheet_name="Courses")

category_ratings = (
    courses.groupby("CourseCategory")["CourseRating"]
    .mean()
    .sort_values(ascending=False)
)

st.subheader("Average Course Rating by Category")

st.bar_chart(category_ratings)

selected_category = st.selectbox(
    "Select Course Category",
    courses["CourseCategory"].unique()
)

filtered_courses = courses[
    courses["CourseCategory"] == selected_category
]

st.dataframe(filtered_courses)