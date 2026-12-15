try:
    num = int(input("Enter a number: "))
    result=100/num
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("Please enter a valid number")
else:
    print("Result is",result)
    print("No exception occurred")