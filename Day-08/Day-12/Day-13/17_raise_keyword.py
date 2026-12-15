def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Amount must be positive")
    if amount > balance:
        raise ValueError("Insufficient balance")
    return balance - amount
try:
    balance = 500
    amount = float(input("Enter withdrawal amount: "))
    remaining = withdraw(balance, amount)
    print("Remaining balance:", remaining)
except ValueError as e:
    print("Error:", e)