import pandas as pd
import os

# Get current project folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Create dataset path
file_path = os.path.join(BASE_DIR, "data", "raw", "EduPro_Online_Platform.xlsx")

print("File Path:", file_path)

# Load sheets
users = pd.read_excel(file_path, sheet_name="Users")
teachers = pd.read_excel(file_path, sheet_name="Teachers")
courses = pd.read_excel(file_path, sheet_name="Courses")
transactions = pd.read_excel(file_path, sheet_name="Transactions")

print(users.head())
# =========================
# DATASET INFORMATION
# =========================

print("\n===== USERS INFO =====")
print(users.info())

print("\n===== TEACHERS INFO =====")
print(teachers.info())

print("\n===== COURSES INFO =====")
print(courses.info())

print("\n===== TRANSACTIONS INFO =====")
print(transactions.info())

# =========================
# MISSING VALUES
# =========================

print("\n===== MISSING VALUES =====")

print("\nUsers Missing Values")
print(users.isnull().sum())

print("\nTeachers Missing Values")
print(teachers.isnull().sum())

print("\nCourses Missing Values")
print(courses.isnull().sum())

print("\nTransactions Missing Values")
print(transactions.isnull().sum())

# =========================
# DUPLICATES
# =========================

print("\n===== DUPLICATES =====")

print("Users Duplicates:", users.duplicated().sum())
print("Teachers Duplicates:", teachers.duplicated().sum())
print("Courses Duplicates:", courses.duplicated().sum())
print("Transactions Duplicates:", transactions.duplicated().sum())