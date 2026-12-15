try:
    num1 = int(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    result = num1 + num2
    print("Sum:", result)
except ValueError:
    print("Conversion error: Enter valid numeric values")