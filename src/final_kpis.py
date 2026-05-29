import pandas as pd
import os

# =========================
# FILE PATH
# =========================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

file_path = os.path.join(
    BASE_DIR,
    "data",
    "raw",
    "EduPro_Online_Platform.xlsx"
)

# =========================
# LOAD DATA
# =========================

teachers = pd.read_excel(file_path, sheet_name="Teachers")
courses = pd.read_excel(file_path, sheet_name="Courses")
transactions = pd.read_excel(file_path, sheet_name="Transactions")

# =========================
# KPI 1
# Average Teacher Rating
# =========================

avg_teacher_rating = teachers["TeacherRating"].mean()

# =========================
# KPI 2
# Average Course Rating
# =========================

avg_course_rating = courses["CourseRating"].mean()

# =========================
# KPI 3
# Rating Consistency Index
# =========================

rating_consistency = teachers["TeacherRating"].std()

# =========================
# KPI 4
# Experience Impact Score
# =========================

experience_impact = teachers["YearsOfExperience"].corr(
    teachers["TeacherRating"]
)

# =========================
# KPI 5
# Enrollment Influence Ratio
# =========================

enrollment_influence = (
    transactions.groupby("TeacherID")
    .size()
    .mean()
)

# =========================
# DISPLAY KPIs
# =========================

print("\n===== FINAL KPI SUMMARY =====")

print(f"Average Teacher Rating      : {avg_teacher_rating:.2f}")
print(f"Average Course Rating       : {avg_course_rating:.2f}")
print(f"Rating Consistency Index    : {rating_consistency:.2f}")
print(f"Experience Impact Score     : {experience_impact:.3f}")
print(f"Enrollment Influence Ratio  : {enrollment_influence:.2f}")