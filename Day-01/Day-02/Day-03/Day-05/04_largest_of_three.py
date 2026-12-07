a = int(input("Enter num1: "))
b = int(input("Enter num2: "))
c = int(input("Enter num3: "))
if a>b and a>c:
    print("The largest number is",a)
elif b>c:
    print("The largest number is",b)
else:
    print("The largest number is",c)
    