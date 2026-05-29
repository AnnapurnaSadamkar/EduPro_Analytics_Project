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

teachers = pd.read_excel(file_path, sheet_name="Teachers")

expertise_rating = (
    teachers.groupby("Expertise")["TeacherRating"]
    .mean()
    .sort_values(ascending=False)
)

print(expertise_rating)

plt.figure(figsize=(10,6))
expertise_rating.plot(kind="bar")

plt.title("Average Teacher Rating by Expertise")
plt.xlabel("Expertise")
plt.ylabel("Average Teacher Rating")

plt.tight_layout()
plt.show()