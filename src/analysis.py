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

users = pd.read_excel(file_path, sheet_name="Users")
teachers = pd.read_excel(file_path, sheet_name="Teachers")
courses = pd.read_excel(file_path, sheet_name="Courses")
transactions = pd.read_excel(file_path, sheet_name="Transactions")

# =========================
# MERGE DATASETS
# =========================

merged_data = transactions.merge(
    users,
    on="UserID",
    how="left"
)

merged_data = merged_data.merge(
    courses,
    on="CourseID",
    how="left"
)

merged_data = merged_data.merge(
    teachers,
    on="TeacherID",
    how="left"
)

# =========================
# RENAME COLUMNS
# =========================

merged_data.rename(columns={
    "Age_x": "UserAge",
    "Gender_x": "UserGender",
    "Age_y": "TeacherAge",
    "Gender_y": "TeacherGender"
}, inplace=True)

# =========================
# DISPLAY DATA
# =========================

print("\n===== MERGED DATA =====")
print(merged_data.head())

print("\n===== SHAPE OF MERGED DATA =====")
print(merged_data.shape)

print("\n===== COLUMN NAMES =====")
print(merged_data.columns)
# Correlation between experience and teacher rating

correlation = teachers["YearsOfExperience"].corr(
    teachers["TeacherRating"]
)

print("\n===== CORRELATION =====")
print(f"Experience vs Teacher Rating: {correlation:.3f}")
# =========================
# =========================
# ENROLLMENTS BY TEACHER
# =========================

teacher_enrollments = (
    merged_data.groupby(
        ["TeacherName", "TeacherRating"]
    )
    .size()
    .reset_index(name="Enrollments")
)

print("\n===== TOP TEACHERS BY ENROLLMENTS =====")

print(
    teacher_enrollments
    .sort_values(
        by="Enrollments",
        ascending=False
    )
    .head(10)
)

# =========================
# SAVE MERGED DATA
# =========================

merged_data.to_csv(
    "data/processed/merged_data.csv",
    index=False
)

print("\nMerged dataset saved successfully!")