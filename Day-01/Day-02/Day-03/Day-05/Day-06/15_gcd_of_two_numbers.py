a = int(input("Enter num1: "))
b = int(input("Enter num2: "))
a = abs(a)
b = abs(b)
while b != 0:
    a,b=b,a%b
print("GCD:",a)