student_records = {}
student_names = set()
while True:
    print("\n===== STUDENT RECORD MANAGEMENT =====")
    print("1. Add Student")
    print("2. Update Student Marks")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Display All Records")
    print("6. Find Student with Highest Marks")
    print("7. Exit")
    choice = int(input("Enter your choice: "))
    # 1. Add Student
    if choice == 1:
        name = input("Enter student name: ")
        if name in student_names:
            print("Student already exists")
        else:
            marks = int(input("Enter marks: "))
            student_records[name] = marks
            student_names.add(name)
            print("Student added successfully")
    # 2. Update Student Marks
    elif choice == 2:
        name = input("Enter student name: ")
        if name in student_records:
            marks = int(input("Enter new marks: "))
            student_records[name] = marks
            print("Marks updated successfully")
        else:
            print("Student not found")
    # 3. Search Student
    elif choice == 3:
        name = input("Enter student name: ")
        if name in student_records:
            print("Name:", name)
            print("Marks:", student_records[name])
        else:
            print("Student not found")
    # 4. Delete Student
    elif choice == 4:
        name = input("Enter student name: ")
        if name in student_records:
            student_records.pop(name)
            student_names.remove(name)
            print("Student deleted successfully")
        else:
            print("Student not found")
    # 5. Display All Records
    elif choice == 5:
        if len(student_records) == 0:
            print("No student records available")
        else:
            print("\nStudent Records:")
            for name, marks in student_records.items():
                print(name, ":", marks)
    # 6. Find Student with Highest Marks
    elif choice == 6:
        if len(student_records) == 0:
            print("No student records available")
        else:
            highest = -1
            highest_student = ""
            for name, marks in student_records.items():
                if marks > highest:
                    highest = marks
                    highest_student = name
            print("Highest Marks:", highest)
            print("Student Name:", highest_student)
    # 7. Exit
    elif choice == 7:
        print("Thank you!")
        break
    else:
        print("Invalid choice. Try again.")
