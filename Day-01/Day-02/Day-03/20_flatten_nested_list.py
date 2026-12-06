nested = [[1,2],[3,4],[5,6]]
flat=[]
for i in nested:
    for j in i:
        flat.append(j)
print(flat)