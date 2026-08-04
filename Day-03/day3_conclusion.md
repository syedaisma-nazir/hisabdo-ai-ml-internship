# Day 3 – Student Performance Analysis Conclusion

## Overview

For Day 3 of the HisabDo AI/ML Internship, a student performance dataset containing 35 student records was analyzed using Python and Pandas.

The dataset included:

- Student Name
- Age
- Gender
- Course
- Attendance
- Assignment Score
- Midterm Score
- Final Score

The analysis focused on data loading, data cleaning, basic statistical analysis, and visualization. No Machine Learning model was used.

## Data Cleaning

The dataset was checked for missing and invalid values.

Numeric columns were converted to appropriate numeric data types. Invalid values outside the expected ranges were treated as missing values. Missing numeric values were then handled using the median of the corresponding column.

This ensured that the dataset could be analyzed reliably.

## Analysis Performed

The following analyses were performed:

1. Basic information about the dataset was displayed.
2. Average assignment, midterm, and final scores were calculated.
3. Students with the highest and lowest final scores were identified.
4. Students with attendance below 75% were identified.
5. Students at risk of failing were identified using attendance and overall score.
6. Average overall score was calculated for each course.
7. The correlation between attendance and final score was calculated.
8. Three visualizations were created using Matplotlib.

## Visualizations

### 1. Score Distribution

The score distribution chart shows how the students' final scores are distributed across different score ranges.

### 2. Average Score by Course

The course comparison chart shows the average overall score for each course and helps identify differences in student performance across courses.

### 3. Attendance vs Final Score

The scatter plot compares student attendance with their final scores. It helps visualize whether students with higher attendance generally achieve better final results.

## Conclusion

The Day 3 project provided practical experience in working with a real-world style student dataset.

Using Pandas, the data was loaded, cleaned, filtered, grouped, and analyzed. Matplotlib was then used to create visualizations that made the results easier to understand.

The analysis demonstrates an important data analysis workflow:

**Dataset → Data Cleaning → Analysis → Visualization → Findings**

This project also provides a foundation for future AI and Machine Learning tasks, where clean and well-understood data is essential before building predictive models.

## Tools Used

- Python
- Pandas
- Matplotlib
- CSV
- Visual Studio Code
- Git and GitHub