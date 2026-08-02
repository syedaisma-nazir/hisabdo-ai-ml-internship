# Day 2 – Student Data Analysis

## Objective

The objective of Day 2 was to practice Python data handling and learn the basics of the Pandas library.

## Topics Covered

- Python variables and data types
- Lists
- Dictionaries
- Loops
- Functions
- Basic data handling
- Introduction to Pandas
- Pandas DataFrames
- Data filtering
- Basic calculations

## Project

### Student Data Analysis

The project contains information about 12 students, including:

- Name
- Age
- Course
- Marks

The student information was initially stored using a Python list of dictionaries.

The data was then converted into a Pandas DataFrame.

## Analysis Performed

The program performs the following analysis:

1. Displays all students.
2. Displays students with marks above 70.
3. Calculates the average marks.
4. Finds the student with the highest marks.
5. Finds the student with the lowest marks.
6. Displays the total number of students.

## Pandas Concepts Used

### DataFrame

A DataFrame is a two-dimensional data structure provided by Pandas that organizes data into rows and columns.

The project creates the DataFrame using:

```python
df = pd.DataFrame(students)