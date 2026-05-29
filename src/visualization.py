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
# LOAD COURSES DATA
# =========================

courses = pd.read_excel(
    file_path,
    sheet_name="Courses"
)

# =========================
# CATEGORY-WISE RATINGS
# =========================

category_ratings = (
    courses.groupby("CourseCategory")["CourseRating"]
    .mean()
    .sort_values(ascending=False)
)

print("\n===== CATEGORY RATINGS =====")
print(category_ratings)

# =========================
# BAR CHART
# =========================

plt.figure(figsize=(10, 6))

category_ratings.plot(
    kind="bar"
)

plt.title("Average Course Rating by Category")
plt.xlabel("Course Category")
plt.ylabel("Average Rating")

plt.xticks(rotation=45)

plt.grid(True)

plt.tight_layout()

plt.show()