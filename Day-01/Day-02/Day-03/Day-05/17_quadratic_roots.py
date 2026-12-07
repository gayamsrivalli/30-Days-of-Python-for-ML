print("Enter coefficients of equation: ")

a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))

if a == 0:
    print("It is not a quadratic equation")

else:
    d = (b**2) - (4*a*c)

    print("Discriminant:", d)

    if d > 0:
        print("Two distinct real roots")

    elif d == 0:
        print("Two equal real roots")

    else:
        print("Two complex roots")