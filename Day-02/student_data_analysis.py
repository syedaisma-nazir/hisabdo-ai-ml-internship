# Day 2 - Student Data Analysis
# This program uses Python and Pandas to perform basic data analysis.

import pandas as pd


# Student data stored using a list of dictionaries
students = [
    {"Name": "Ali", "Age": 20, "Course": "Computer Science", "Marks": 85},
    {"Name": "Ayesha", "Age": 21, "Course": "Software Engineering", "Marks": 78},
    {"Name": "Ahmed", "Age": 19, "Course": "Information Technology", "Marks": 65},
    {"Name": "Fatima", "Age": 22, "Course": "Computer Science", "Marks": 92},
    {"Name": "Hassan", "Age": 20, "Course": "Data Science", "Marks": 71},
    {"Name": "Zainab", "Age": 21, "Course": "Artificial Intelligence", "Marks": 88},
    {"Name": "Usman", "Age": 23, "Course": "Software Engineering", "Marks": 56},
    {"Name": "Maryam", "Age": 20, "Course": "Computer Science", "Marks": 74},
    {"Name": "Bilal", "Age": 22, "Course": "Information Technology", "Marks": 63},
    {"Name": "Hira", "Age": 19, "Course": "Data Science", "Marks": 95},
    {"Name": "Hamza", "Age": 21, "Course": "Artificial Intelligence", "Marks": 69},
    {"Name": "Sana", "Age": 20, "Course": "Computer Science", "Marks": 81}
]


# Convert the list of dictionaries into a Pandas DataFrame
df = pd.DataFrame(students)


# 1. Display all students
print("\n===== ALL STUDENTS =====")
print(df.to_string(index=False))


# 2. Display students with marks above 70
students_above_70 = df[df["Marks"] > 70]

print("\n===== STUDENTS WITH MARKS ABOVE 70 =====")
print(students_above_70.to_string(index=False))


# 3. Calculate the average marks
average_marks = df["Marks"].mean()

print("\n===== AVERAGE MARKS =====")
print(f"Average Marks: {average_marks:.2f}")


# 4. Find the student with the highest marks
highest_marks = df["Marks"].max()
highest_student = df[df["Marks"] == highest_marks]

print("\n===== HIGHEST MARKS =====")
print(highest_student.to_string(index=False))


# 5. Find the student with the lowest marks
lowest_marks = df["Marks"].min()
lowest_student = df[df["Marks"] == lowest_marks]

print("\n===== LOWEST MARKS =====")
print(lowest_student.to_string(index=False))


# 6. Display the total number of students
total_students = len(df)

print("\n===== TOTAL NUMBER OF STUDENTS =====")
print(f"Total Students: {total_students}")