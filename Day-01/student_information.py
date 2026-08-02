# Student Information & Eligibility System

def display_student_info(name, age, course, marks):
    print("\n--- Student Information ---")
    print("Name:", name)
    print("Age:", age)
    print("Course:", course)
    print("Marks:", marks)


# Taking information from the user
name = input("Enter your name: ")
age = int(input("Enter your age: "))
course = input("Enter your course: ")
marks = float(input("Enter your marks: "))

# Storing subjects in a list
subjects = ["Python", "Artificial Intelligence", "Machine Learning"]

print("\nSubjects in the program:")
for subject in subjects:
    print("-", subject)

# Calling the function
display_student_info(name, age, course, marks)

# Checking eligibility using if/else
if marks >= 50:
    print("\nEligibility: You are eligible for the next level.")
else:
    print("\nEligibility: You need to improve your marks.")

print("\nThank you for using the Student Information System!")