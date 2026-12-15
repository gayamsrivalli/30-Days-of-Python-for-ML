try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    numbers = [10, 20, 30]
    index = int(input("Enter list index: "))
    result = a / b
    print("Division result:", result)
    print("List element:", numbers[index])
except ValueError:
    print("Please enter valid integers")
except ZeroDivisionError:
    print("Cannot divide by zero")
except IndexError:
    print("Invalid list index")