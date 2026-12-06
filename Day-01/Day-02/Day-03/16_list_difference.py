a = [10,20,30,40]
b = [20,40,50]
diff = []
for i in a:
    if i not in b:
        diff.append(i)
print("Difference:",diff)