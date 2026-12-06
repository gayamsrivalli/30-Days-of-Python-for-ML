a = [10,20,10,30,20,40]
unique = []
for i in a:
    if i not in unique:
        unique.append(i)
print(unique)