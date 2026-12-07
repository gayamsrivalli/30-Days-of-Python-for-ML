a = float(input("Enter num1: "))
b = float(input("Enter num2: "))
op = input("Enter a operator(+,-,*,/): ")
if op=='+':
    print(a+b)
elif op=='-':
    print(a-b)
elif op=='*':
    print(a*b)
elif op=='/':
    if b!=0:
        print(a/b)
    else:
        print('division is not possible')
else:
    print("Enter correct operator")
