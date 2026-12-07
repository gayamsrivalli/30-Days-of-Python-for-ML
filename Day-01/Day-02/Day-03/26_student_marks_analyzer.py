# Accept marks of 5 subjects
marks = []

print("Enter marks of 5 subjects:")

for i in range(5):
    mark = int(input(f"Subject {i+1}: "))
    marks.append(mark)

# Calculate total
total = 0

for mark in marks:
    total += mark

# Calculate average
average = total / 5

# Find highest and lowest marks
highest = max(marks)
lowest = min(marks)

# Sort marks in ascending order
marks.sort()

# Display marks above average
above_average = []

for mark in marks:
    if mark > average:
        above_average.append(mark)

# Accept student details and store in tuple
name = input("\nEnter student name: ")
roll_number = input("Enter roll number: ")
course = input("Enter course: ")

student_details = (name, roll_number, course)

# Display results
print("\n----- STUDENT MARKS REPORT -----")
print("Marks:", marks)
print("Total marks:", total)
print("Average marks:", average)
print("Highest mark:", highest)
print("Lowest mark:", lowest)
print("Sorted marks:", marks)
print("Marks above average:", above_average)
print("Student details:", student_details)