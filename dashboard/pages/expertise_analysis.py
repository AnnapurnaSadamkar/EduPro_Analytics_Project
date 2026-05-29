import streamlit as st
import pandas as pd
import os

st.title("🎯 Expertise Analysis")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

file_path = os.path.join(
    BASE_DIR,
    "data",
    "raw",
    "EduPro_Online_Platform.xlsx"
)

teachers = pd.read_excel(file_path, sheet_name="Teachers")

expertise_rating = (
    teachers.groupby("Expertise")["TeacherRating"]
    .mean()
    .sort_values(ascending=False)
)

st.subheader("Average Teacher Rating by Expertise")

st.bar_chart(expertise_rating)

selected_expertise = st.selectbox(
    "Select Expertise",
    teachers["Expertise"].unique()
)

filtered_teachers = teachers[
    teachers["Expertise"] == selected_expertise
]

st.dataframe(filtered_teachers)