import streamlit as st
import pandas as pd
import os

st.title("👨‍🏫 Instructor Dashboard")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

file_path = os.path.join(
    BASE_DIR,
    "data",
    "raw",
    "EduPro_Online_Platform.xlsx"
)

teachers = pd.read_excel(file_path, sheet_name="Teachers")

top_teachers = (
    teachers[["TeacherName", "Expertise", "TeacherRating"]]
    .sort_values(by="TeacherRating", ascending=False)
    .head(10)
)

st.subheader("Top 10 Instructors")

st.dataframe(top_teachers)

st.subheader("Top Instructor Ratings")

st.bar_chart(
    top_teachers.set_index("TeacherName")["TeacherRating"]
)