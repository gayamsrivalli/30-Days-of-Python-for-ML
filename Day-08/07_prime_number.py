def prime(n):
    found=True
    if n==0 or n==1:
        return "not a prime"
    else:
        for i in range(2,n):
            if n%i==0:
                found=False
        if found:
            return "prime number"
        else:
            return "not a prime number"
result = prime(5)
print(result)
        