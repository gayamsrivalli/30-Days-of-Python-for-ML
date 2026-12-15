while True:
    try:
        num = int(input("Enter a positive number: "))
        if num <= 0:
            raise ValueError("Number must be positive")
        print("Valid number:", num)
        break
    except ValueError as e:
        print("Invalid input:", e)
        print("Please try again.")