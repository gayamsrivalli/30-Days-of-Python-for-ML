n = int(input("Enter a number: "))
reverse = 0
while n>0:
    digit = n%10
    reverse = 10*reverse+digit
    n = n//10
if n<0:
    reverse = -reverse
print(reverse)