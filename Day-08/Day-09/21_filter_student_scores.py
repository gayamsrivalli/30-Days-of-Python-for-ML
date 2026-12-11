students = [
    ("Rahul", 85),
    ("Anu", 70),
    ("Priya", 92),
    ("Kiran", 65),
    ("Ravi", 80)
]
result = filter(lambda x:x[1]>75,students)
print(list(result))