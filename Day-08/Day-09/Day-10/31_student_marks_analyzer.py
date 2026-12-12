students = {
    "Rahul": 85,
    "Anu": 65,
    "Priya": 92,
    "Kiran": 45,
    "Ravi": 78,
    "Sneha": 55
}

# 1. Students who scored above 75
above_75 = {
    name: marks
    for name, marks in students.items()
    if marks > 75
}

# 2. List of passing students (marks >= 40)
passing = [name for name, marks in students.items() if marks >= 40]

# 3. List of failing students (marks < 40)
failing = [name for name, marks in students.items() if marks < 40]

# 4. Student names in uppercase
uppercase_names = [name.upper() for name in students]

# 5. Dictionary of student names and grades
grades = {
    name: (
        "A" if marks >= 90 else
        "B" if marks >= 75 else
        "C" if marks >= 60 else
        "D" if marks >= 40 else
        "F"
    )
    for name, marks in students.items()
}

# 6. Squares of all marks
squares = [marks ** 2 for marks in students.values()]

# Display results
print("===== STUDENT MARKS ANALYZER =====")

print("\nStudents Scoring Above 75:")
print(above_75)

print("\nPassing Students:")
print(passing)

print("\nFailing Students:")
print(failing)

print("\nUppercase Student Names:")
print(uppercase_names)

print("\nStudent Grades:")
print(grades)

print("\nSquares of All Marks:")
print(squares)