marks = {
    'rahul':85,
    'arjun':95,
    'priya':75
}
sorted_marks={}
values = list(marks.values())
values.sort()
for value in values:
    for subject in marks:
        if marks[subject]==value:
            sorted_marks[subject]=value
print(sorted_marks)