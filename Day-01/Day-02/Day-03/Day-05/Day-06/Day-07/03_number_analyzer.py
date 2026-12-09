n = float(input("Enter a number: "))
n = abs(n)
if n==0:
    print("Zero")
elif n<0:
    print("Negetive number")
else:
    print("Positive number")
if n%2==0:
    print("Even number")
else:
    print("Odd number")
digit = 0
total = 0
while n>0:
    digit = n%10
    total += digit
    n = n//10
print(total)