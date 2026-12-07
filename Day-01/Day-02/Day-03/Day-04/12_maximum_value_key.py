marks = {
    'maths': 90,
    'python': 95,
    'dbms': 85
}

highest = 0
highest_subject = ""

for subject, score in marks.items():
    if score > highest:
        highest = score
        highest_subject = subject

print("Highest marks:", highest)
print("Subject:", highest_subject)