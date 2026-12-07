# Problem statement: Student Management System
# Develop a Python program that connects to a database and manages student records.

# The program should perform the following operations:
# 1. Create a student table.
# 2. Insert student details (ID, Name, Age, Course).
# 3. Retrieve and display all student records.
# 4. Close the database connection.
# Database: SQLite

import sqlite3

# Connect to database
connection = sqlite3.connect("students.db")

print("Database connected successfully!")

# Create cursor
cursor = connection.cursor()

# Create student table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    course TEXT
)
""")

# Insert student records
students = [
    (1, "Chandu", 23, "Python"),
    (2, "Rahul", 22, "Django"),
    (3, "Priya", 24, "Java"),
]

cursor.executemany(
    """
INSERT OR REPLACE INTO students
(id, name, age, course)
VALUES (?, ?, ?, ?)
""",
    students,
)

# Save changes
connection.commit()

print("Student records inserted successfully!")

# Retrieve records
cursor.execute("SELECT * FROM students")

records = cursor.fetchall()

# Display records
print("\n----- STUDENT DETAILS -----")

print("ID   Name       Age   Course")

for student in records:
    print(student[0], student[1], student[2], student[3])

print("\nStudent records retrieved successfully!")

# Close connection
connection.close()

print("\nDatabase connection closed.")
