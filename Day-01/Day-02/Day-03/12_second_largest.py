a = [10,50,30,20,40]
unique = []
for i in a:
    if i not in unique:
        unique.append(i)
unique.sort(reverse=True)
n = len(unique)
print("Second Largest:",unique[1])