# Integer
student_id = 101

# String
student_name = "Chandu"

# Float
percentage = 85.75

# Boolean
is_passed = True

# List
subjects = ["Python", "Java", "SQL"]

# Tuple
grades = ("A", "B", "A")

# Set
unique_marks = {80, 90, 85, 80}

# Dictionary
student = {
    "id": student_id,
    "name": student_name,
    "percentage": percentage,
    "passed": is_passed,
    "subjects": subjects,
}

# None
remarks = None

print(student)
print(type(student))


# ####operators#####
# """Problem Statement:

# Write a Python program to store student details, calculate total marks and average percentage, and check whether the student is eligible to pass.

# The program should:
# 1. Store student name, age, and marks in 3 subjects.
# 2. Calculate total marks.
# 3. Calculate average marks.
# 4. Check whether the student passed or failed.
# 5. Check whether the student is eligible for a scholarship.
# 6. Display all student details."""
# Student Details
name = "Chandu"
age = 22

# Subject Marks
marks1 = 80
marks2 = 75
marks3 = 90

# Other Details
attendance = 85.5
is_registered = True

subjects = ["Python", "Java", "SQL"]
remarks = None

# 1. Arithmetic Operators
total_marks = marks1 + marks2 + marks3
average = total_marks / 3

print("Total Marks:", total_marks)
print("Average:", average)

# 2. Comparison Operators
passed = average >= 40

print("Passed:", passed)

# 3. Logical Operators
scholarship = average >= 80 and attendance >= 75

print("Scholarship Eligible:", scholarship)

# 4. Assignment Operators
total_marks += 5

print("Updated Total Marks:", total_marks)

# 5. Membership Operators
print("Python Subject:", "Python" in subjects)

# 6. Identity Operators
print("Remarks Not Available:", remarks is None)

# 7. Bitwise Operators
a = 5
b = 3

print("Bitwise AND:", a & b)

# Student Dictionary
student_details = {
    "name": name,
    "age": age,
    "subjects": subjects,
    "total_marks": total_marks,
    "average": average,
    "passed": passed,
}

print("\nStudent Details:")
print(student_details)
