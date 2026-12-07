n = float(input("Enter a number: "))
if n.is_integer():
    m = int(n)
    if n%2==0:
        print("The number is even")
    else:
        print("The number is odd")
else:
    print("Even or odd is defined only for whole numbers")