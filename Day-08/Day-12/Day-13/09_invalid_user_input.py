try:
    age = int(input("Enter your age: "))
    if age < 0:
        raise ValueError("Age cannot be negative")
    print("Your age is:", age)
    if age >= 18:
        print("You are eligible to vote")
    else:
        print("You are not eligible to vote")
except ValueError as e:
    print("Invalid input:", e)
    