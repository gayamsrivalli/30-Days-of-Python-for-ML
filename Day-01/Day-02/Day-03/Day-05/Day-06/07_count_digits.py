n = int(input("Enter number: "))
count = 0
n = abs(n)
if n==0:
    count = 1
else:
    while n>0:
        n = n//10
        count +=1
print(count)