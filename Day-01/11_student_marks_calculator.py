name = input("Enter student name: ")
age = int(input("Enter age: "))
college = input("Enter college name: ")
branch = input("Enter branch: ")
s1 = int(input("Enter marks in subject 1: "))
s2 = int(input("Enter marks in subject 2: "))
s3 = int(input("Enter marks in subject 3: "))
avg = (s1+s2+s3)/3
total = s1+s2+s3
print("----STUDENT REPORT----")
print(f"Name: {name}\nAge: {age}\nCollege: {college}\nSubject 1: {s1}\nSubject 2: {s2}\nSubject 3: {s3}\nTotal Marks: {total}\nAverage Marks: {avg}")
print("----DATA TYPES----")
print(f"Name: {type(name)}\nAge: {type(age)}\nMarks: {type(total)}")