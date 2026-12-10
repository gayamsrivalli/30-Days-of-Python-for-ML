def palindrome(n):
    original = n
    total = 0
    while n>0:
        digit = n%10
        total = total*10+digit
        n = n//10
    if original==total:
        return "Palindrome"
    else:
        return "Not a palindrome"
result = palindrome(313)
print(result)

