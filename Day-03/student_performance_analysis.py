# Day 3 - Student Performance Analysis
# Python + Pandas + Matplotlib
#
# This program loads, cleans, analyzes, and visualizes
# a student performance dataset.

import pandas as pd
import matplotlib.pyplot as plt


# --------------------------------------------------
# 1. LOAD THE DATASET
# --------------------------------------------------

file_path = "Day-03/student_performance.csv"

df = pd.read_csv(file_path)

print("\n===== DATASET LOADED SUCCESSFULLY =====")
print(df)


# --------------------------------------------------
# 2. BASIC INFORMATION ABOUT THE DATASET
# --------------------------------------------------

print("\n===== BASIC INFORMATION =====")

print("\nNumber of rows and columns:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nDataset information:")
df.info()

print("\nFirst 5 records:")
print(df.head())


# --------------------------------------------------
# 3. CHECK FOR MISSING AND INVALID VALUES
# --------------------------------------------------

print("\n===== DATA QUALITY CHECK =====")

print("\nMissing values before cleaning:")
print(df.isnull().sum())


# Convert score and attendance columns to numeric.
# Invalid values will become NaN.
numeric_columns = [
    "Age",
    "Attendance",
    "Assignment Score",
    "Midterm Score",
    "Final Score"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")


print("\nMissing/invalid values after checking:")
print(df[numeric_columns].isnull().sum())


# --------------------------------------------------
# 4. HANDLE MISSING AND INVALID VALUES
# --------------------------------------------------

# Valid ranges:
# Age: 15-30
# Attendance: 0-100
# Scores: 0-100

df.loc[(df["Age"] < 15) | (df["Age"] > 30), "Age"] = pd.NA

df.loc[
    (df["Attendance"] < 0) | (df["Attendance"] > 100),
    "Attendance"
] = pd.NA

score_columns = [
    "Assignment Score",
    "Midterm Score",
    "Final Score"
]

for column in score_columns:
    df.loc[
        (df[column] < 0) | (df[column] > 100),
        column
    ] = pd.NA


# Fill missing numeric values with the column median.
for column in numeric_columns:
    if df[column].isnull().any():
        df[column] = df[column].fillna(df[column].median())


print("\n===== DATA AFTER CLEANING =====")
print("\nRemaining missing values:")
print(df.isnull().sum())


# --------------------------------------------------
# 5. AVERAGE SCORES
# --------------------------------------------------

print("\n===== AVERAGE SCORES =====")

average_assignment = df["Assignment Score"].mean()
average_midterm = df["Midterm Score"].mean()
average_final = df["Final Score"].mean()

print(f"Average Assignment Score: {average_assignment:.2f}")
print(f"Average Midterm Score: {average_midterm:.2f}")
print(f"Average Final Score: {average_final:.2f}")


# Calculate an overall score for each student.
df["Overall Score"] = (
    df["Assignment Score"]
    + df["Midterm Score"]
    + df["Final Score"]
) / 3

print(f"Average Overall Score: {df['Overall Score'].mean():.2f}")


# --------------------------------------------------
# 6. HIGHEST AND LOWEST SCORES
# --------------------------------------------------

print("\n===== HIGHEST AND LOWEST SCORES =====")

highest_final = df["Final Score"].max()
lowest_final = df["Final Score"].min()

highest_student = df.loc[df["Final Score"].idxmax()]
lowest_student = df.loc[df["Final Score"].idxmin()]

print(
    f"Highest Final Score: {highest_final:.2f} "
    f"- {highest_student['Student Name']}"
)

print(
    f"Lowest Final Score: {lowest_final:.2f} "
    f"- {lowest_student['Student Name']}"
)


# --------------------------------------------------
# 7. STUDENTS WITH ATTENDANCE BELOW 75%
# --------------------------------------------------

print("\n===== STUDENTS WITH ATTENDANCE BELOW 75% =====")

low_attendance = df[df["Attendance"] < 75]

if low_attendance.empty:
    print("No students have attendance below 75%.")
else:
    print(
        low_attendance[
            ["Student Name", "Course", "Attendance", "Final Score"]
        ].to_string(index=False)
    )


# --------------------------------------------------
# 8. IDENTIFY STUDENTS AT RISK OF FAILING
# --------------------------------------------------

# A student is considered at risk if:
# Overall Score is below 60 OR Attendance is below 75%.

at_risk = df[
    (df["Overall Score"] < 60)
    | (df["Attendance"] < 75)
]

print("\n===== STUDENTS AT RISK OF FAILING =====")

if at_risk.empty:
    print("No students are currently identified as at risk.")
else:
    print(
        at_risk[
            [
                "Student Name",
                "Course",
                "Attendance",
                "Overall Score"
            ]
        ].sort_values(
            by="Overall Score"
        ).to_string(index=False)
    )


# --------------------------------------------------
# 9. AVERAGE SCORE BY COURSE
# --------------------------------------------------

print("\n===== AVERAGE SCORE BY COURSE =====")

course_average = (
    df.groupby("Course")["Overall Score"]
    .mean()
    .sort_values(ascending=False)
)

print(course_average)


# --------------------------------------------------
# 10. RELATIONSHIP BETWEEN ATTENDANCE AND FINAL SCORE
# --------------------------------------------------

correlation = df["Attendance"].corr(df["Final Score"])

print("\n===== ATTENDANCE AND FINAL SCORE RELATIONSHIP =====")

print(
    f"Correlation between Attendance and Final Score: "
    f"{correlation:.2f}"
)

if correlation > 0:
    print(
        "The relationship is positive: students with higher "
        "attendance generally tend to have higher final scores."
    )
elif correlation < 0:
    print(
        "The relationship is negative: higher attendance is "
        "associated with lower final scores in this dataset."
    )
else:
    print(
        "There is little or no linear relationship between "
        "attendance and final score."
    )


# --------------------------------------------------
# 11. CREATE CHARTS FOLDER
# --------------------------------------------------

import os

os.makedirs("Day-03/charts", exist_ok=True)


# --------------------------------------------------
# 12. CHART 1 - SCORE DISTRIBUTION
# --------------------------------------------------

plt.figure(figsize=(8, 5))

plt.hist(
    df["Final Score"],
    bins=8,
    edgecolor="black"
)

plt.title("Distribution of Final Scores")
plt.xlabel("Final Score")
plt.ylabel("Number of Students")

plt.tight_layout()

plt.savefig("Day-03/charts/score_distribution.png")

plt.show()


# --------------------------------------------------
# 13. CHART 2 - AVERAGE SCORE BY COURSE
# --------------------------------------------------

plt.figure(figsize=(9, 5))

course_average.plot(
    kind="bar",
    edgecolor="black"
)

plt.title("Average Overall Score by Course")
plt.xlabel("Course")
plt.ylabel("Average Overall Score")
plt.xticks(rotation=30, ha="right")

plt.tight_layout()

plt.savefig("Day-03/charts/average_score_by_course.png")

plt.show()


# --------------------------------------------------
# 14. CHART 3 - ATTENDANCE VS FINAL SCORE
# --------------------------------------------------

plt.figure(figsize=(8, 5))

plt.scatter(
    df["Attendance"],
    df["Final Score"]
)

plt.title("Attendance vs Final Score")
plt.xlabel("Attendance (%)")
plt.ylabel("Final Score")

plt.tight_layout()

plt.savefig("Day-03/charts/attendance_vs_final_score.png")

plt.show()


# --------------------------------------------------
# 15. FINAL SUMMARY
# --------------------------------------------------

print("\n===== ANALYSIS COMPLETED =====")

print(f"Total Students: {len(df)}")
print(f"Average Final Score: {average_final:.2f}")
print(f"Students Below 75% Attendance: {len(low_attendance)}")
print(f"Students At Risk: {len(at_risk)}")

print("\nThree charts have been saved in the Day-03/charts folder.")