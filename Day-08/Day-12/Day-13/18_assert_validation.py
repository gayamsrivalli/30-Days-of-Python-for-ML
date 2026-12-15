try:
    age = int(input("Enter your age: "))
    assert age >= 18, "Age must be 18 or above"
    print("Age validated successfully")
except ValueError:
    print("Enter a valid integer")
except AssertionError as e:
    print("Validation failed:", e)