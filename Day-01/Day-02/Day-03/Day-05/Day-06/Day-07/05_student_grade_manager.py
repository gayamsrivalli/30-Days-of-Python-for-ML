n = int(input("How many students?"))
students = {}
for i in range(n):
    names = input(f"Enter Student Name: ")
    marks = float(input("Enter Marks: "))
    students[names]=marks
for names,marks in students.items():
    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    elif marks >= 40:
        grade = "D"
    else:
        grade = "Fail"
    print("\n----- STUDENT GRADE REPORT -----")
    print(f"\nName: {names}")
    print(f"Marks: {marks}")
    print(f"Grade: {grade}")