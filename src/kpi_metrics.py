import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

file_path = os.path.join(
    BASE_DIR,
    "data",
    "raw",
    "EduPro_Online_Platform.xlsx"
)

teachers = pd.read_excel(file_path, sheet_name="Teachers")
courses = pd.read_excel(file_path, sheet_name="Courses")

avg_teacher_rating = teachers["TeacherRating"].mean()
avg_course_rating = courses["CourseRating"].mean()

top_expertise = (
    teachers.groupby("Expertise")["TeacherRating"]
    .mean()
    .sort_values(ascending=False)
)

print("\n===== KPI SUMMARY =====")

print(f"Average Teacher Rating : {avg_teacher_rating:.2f}")
print(f"Average Course Rating  : {avg_course_rating:.2f}")

print("\nTop Expertise Areas:")
print(top_expertise.head())
top_teachers = (
    teachers[["TeacherName", "Expertise", "TeacherRating"]]
    .sort_values(by="TeacherRating", ascending=False)
)

print("\n===== TOP 10 INSTRUCTORS =====")
print(top_teachers.head(10))