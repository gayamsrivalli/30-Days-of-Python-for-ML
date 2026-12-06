a = [10,20,30]
b = [20,30,40]
common = []
for i in a:
    if i in b:
        common.append(i)
print("Common elements:",common)