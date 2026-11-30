# Tuple – Student Details Management
# Easy
# Problem Statement:

# Write a Python program to store student details using a tuple. Display the student's details, access individual elements, count the number of subjects, and find the index of a particular subject.

# Tuple - Store student details

student = ("Ravi", 22, "Python", "Java", "SQL")

# Display student details
print("Student Details:", student)

# Access individual elements
print("Student Name:", student[0])
print("Age:", student[1])

# Display all subjects
print("Subjects:", student[2:])

# Count total subjects
print("Total Subjects:", len(student[2:]))

# Find index of a subject
print("Index of Java:", student.index("Java"))


# String – Student Name Analysis
# Easy
# Problem Statement:

# Write a Python program to take a student's full name as a string. Display the name in uppercase and lowercase, count the total characters, find the first and last character, check whether a particular word exists, and reverse the name.

# String - Student Name Analysis

name = "Ravi Kumar"

# Display the name
print("Student Name:", name)

# Convert to uppercase
print("Uppercase:", name.upper())

# Convert to lowercase
print("Lowercase:", name.lower())

# Count characters
print("Total Characters:", len(name))

# First and last character
print("First Character:", name[0])
print("Last Character:", name[-1])

# Check whether a word exists
print("Is Kumar present?", "Kumar" in name)

# Reverse the name
print("Reversed Name:", name[::-1])
