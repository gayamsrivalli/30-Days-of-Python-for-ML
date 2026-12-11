from functools import reduce
students = {
    "Rahul": 80,
    "Anu": 65,
    "Priya": 90,
    "Kiran": 72,
    "Ravi": 85
}
grade = lambda m: "A" if m >= 90 else "B" if m >= 80 else "C" if m >= 70 else "D" if m >= 60 else "F"
names = list(students.keys())
marks = list(students.values())
bonus_marks = list(map(lambda x: min(x + 5, 100), marks))
updated_students = dict(zip(names, bonus_marks))
above_75 = dict(filter(lambda x: x[1] > 75, updated_students.items()))
total = reduce(lambda x, y: x + y, bonus_marks)
average = total / len(bonus_marks)
topper = max(updated_students, key=updated_students.get)
print("===== STUDENT MARKS ANALYZER =====")
print("\nStudent Results:")
for name, marks in updated_students.items():
    print(f"{name}: {marks} marks - Grade {grade(marks)}")
print("\nStudents Scoring Above 75:")
print(above_75)
print("\nTotal Marks:", total)
print("Average Marks:", round(average, 2))
print("\nHighest Scoring Student:")
print(topper, "-", updated_students[topper], "marks")
