# Problem Statement
# Write a Python program to create a file named students.txt and store student details such as name, age, and marks.

# Your program should perform the following operations:
# 1. Create a file and write student details into it.
# 2. Read and display the student details from the file.
# 3. Append new student details to the existing file.
# 4. Handle exceptions if the file is not found.
# 5. Handle invalid input if the user enters text instead of a number for age or marks.

# Student Details File Management System

try:
    # Get student details
    name = input("Enter Student Name: ")
    age = int(input("Enter Student Age: "))
    marks = float(input("Enter Student Marks: "))

    # Write details into file
    with open("students.txt", "w") as file:
        file.write("Student Name: " + name + "\n")
        file.write("Student Age: " + str(age) + "\n")
        file.write("Student Marks: " + str(marks) + "\n")

    print("\nStudent details saved successfully!")

    # Read details from file
    with open("students.txt", "r") as file:
        print("\n----- Student Details -----")
        print(file.read())

    # Append another student
    with open("students.txt", "a") as file:
        file.write("\nStudent Name: Rahul\n")
        file.write("Student Age: 22\n")
        file.write("Student Marks: 85\n")

    print("New student details added successfully!")

except ValueError:
    print("Error: Please enter valid numbers for age and marks.")

except FileNotFoundError:
    print("Error: File not found.")

except Exception as e:
    print("An error occurred:", e)
