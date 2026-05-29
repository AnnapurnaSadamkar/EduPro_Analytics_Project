import pandas as pd

# Dataset path
file_path = r"S:\EduPro_Analytics_Project\data\raw\EduPro_Online_Platform.xlsx"

# Load sheets
users = pd.read_excel(file_path, sheet_name="Users")
teachers = pd.read_excel(file_path, sheet_name="Teachers")
courses = pd.read_excel(file_path, sheet_name="Courses")
transactions = pd.read_excel(file_path, sheet_name="Transactions")

# Display first 5 rows
print("\n===== USERS DATA =====")
print(users.head())

print("\n===== TEACHERS DATA =====")
print(teachers.head())

print("\n===== COURSES DATA =====")
print(courses.head())

print("\n===== TRANSACTIONS DATA =====")
print(transactions.head())