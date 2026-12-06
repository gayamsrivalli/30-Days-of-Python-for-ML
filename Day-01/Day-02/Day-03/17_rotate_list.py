a = [10,20,30,40,50]
k = int(input("Enter number of positions:"))
n = len(a)
k = k%n
rotated = a[-k:]+a[:-k]
print(rotated)