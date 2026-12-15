try:
    a = int(input("Enter num1: "))
    b = int(input("Enter num2: "))
    result = a/b
    print("Result:",result)
except ZeroDivisionError:
    print("Cannot divide by zero")
