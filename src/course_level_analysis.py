import pandas as pd
import matplotlib.pyplot as plt
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

file_path = os.path.join(
    BASE_DIR,
    "data",
    "raw",
    "EduPro_Online_Platform.xlsx"
)

courses = pd.read_excel(file_path, sheet_name="Courses")

level_ratings = (
    courses.groupby("CourseLevel")["CourseRating"]
    .mean()
    .sort_values(ascending=False)
)

print(level_ratings)

plt.figure(figsize=(8,5))
level_ratings.plot(kind="bar")

plt.title("Average Course Rating by Level")
plt.xlabel("Course Level")
plt.ylabel("Average Rating")

plt.tight_layout()
plt.show()