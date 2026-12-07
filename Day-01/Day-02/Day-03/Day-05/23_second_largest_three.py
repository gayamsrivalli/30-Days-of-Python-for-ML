a = int(input("Enter num1: "))
b = int(input("Enter num2: "))
c = int(input("Enter num3: "))
if a==b and b==c:
    print("Three numbers are equal")
else:
    if b<a<c or c<a<b:
        print("Second largest is:",a)
    elif a<b<c or c<b<a:
        print("Second largest is:",b)
    else:
        print("Second largest is:",c)