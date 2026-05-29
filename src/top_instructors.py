import pandas as pd
import matplotlib.pyplot as plt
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
# LOAD TEACHERS DATA
# =========================

teachers = pd.read_excel(
    file_path,
    sheet_name="Teachers"
)

# =========================
# TOP 10 INSTRUCTORS
# =========================

top_teachers = (
    teachers[["TeacherName", "TeacherRating"]]
    .sort_values(
        by="TeacherRating",
        ascending=False
    )
    .head(10)
)

print("\n===== TOP 10 INSTRUCTORS =====")
print(top_teachers)

# =========================
# BAR CHART
# =========================

plt.figure(figsize=(12, 6))

plt.bar(
    top_teachers["TeacherName"],
    top_teachers["TeacherRating"]
)

plt.title("Top 10 Instructors by Rating")
plt.xlabel("Instructor Name")
plt.ylabel("Teacher Rating")

plt.xticks(rotation=45)

plt.grid(axis="y")

plt.tight_layout()

plt.show()