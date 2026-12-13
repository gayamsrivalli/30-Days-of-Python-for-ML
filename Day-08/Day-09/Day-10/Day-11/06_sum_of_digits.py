def digits(n):
    if n==0:
        return 0
    return (n%10)+digits(n//10)
print(digits(158))