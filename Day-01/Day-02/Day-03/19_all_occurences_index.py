a = [10,20,10,30,10,40]
s = int(input("Enter search number:"))
indices = []
n = len(a)
for i in range(n):
    if a[i]==s:
        indices.append(i)
print("Indices:",indices)