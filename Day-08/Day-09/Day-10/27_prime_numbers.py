numbers = range(1,21)
prime = [
    n for n in numbers
    if n>1 and all(n%i!=0 for i in range(2,n))
]
print(prime)