total = 0
passed = True
for i in range(1, 6):
    marks = float(input(f"Enter marks for subject {i}: "))
    if marks < 0 or marks > 100:
        print("Invalid marks! Marks must be between 0 and 100.")
        passed = False
        break
    total += marks
    if marks < 35:
        passed = False
if passed or i == 5:
    average = total / 5
    print("\n----- Student Result -----")
    print("Total Marks:", total)
    print("Average Marks:", average)
    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 40:
        grade = "D"
    else:
        grade = "F"
    print("Grade:", grade)
    if passed and average >= 40:
        print("Result: PASS")
    else:
        print("Result: FAIL")
