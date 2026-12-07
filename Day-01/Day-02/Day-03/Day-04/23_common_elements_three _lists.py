list1 = [10, 20, 30, 40]
list2 = [20, 30, 50, 60]
list3 = [20, 30, 70, 80]

a = set(list1).intersection(set(list2))
b = a.intersection(set(list3))

print("Common elements:", b)