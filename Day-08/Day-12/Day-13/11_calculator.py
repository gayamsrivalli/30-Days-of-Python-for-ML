try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    operator = input("Enter operator (+,-,*,/): ")
    if operator =="+":
        result = a+b
    elif operator =="-":
        result = a-b
    elif operator =="*":
        result = a*b
    elif operator =="/":
        result = round(a/b,2)
    else:
        raise ValueError("Invalid Operator")
    print("Result:",result)
except ValueError as e:
    print("Input Error:",e)
except ZeroDivisionError:
    print("Cannot divide by zero")
