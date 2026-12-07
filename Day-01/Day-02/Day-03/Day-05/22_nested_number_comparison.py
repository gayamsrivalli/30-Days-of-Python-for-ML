a = int(input("Enter num1: "))
b = int(input("Enter num2: "))
if a>b:
    print("First number is greater")
    if a-b>10:
        print("Difference is greater than 10")
    else:
        print("Difference is not greater than 10")
else:
    print("Second number is greater")
    if b-a>10:
        print("Difference is greater than 10")
    else:
        print("Difference is not greater than 10")
