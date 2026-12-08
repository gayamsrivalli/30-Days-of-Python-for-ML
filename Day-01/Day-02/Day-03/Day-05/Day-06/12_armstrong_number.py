n = int(input("Enter number: "))
o = n
temp = abs(n)
count = len(str(temp))
total = 0
while temp>0:
    digit = temp%10
    total +=digit**count
    temp = temp//10
if o>=0 and total == o:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")