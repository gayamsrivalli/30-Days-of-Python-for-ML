students = {
    "Rahul": 85,
    "Anu": 65,
    "Priya": 92,
    "Kiran": 70,
    "Ravi": 80
}
result = {
    name: marks
    for name, marks in students.items()
    if marks > 75
}
print(result)