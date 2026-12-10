def gcd(a,b):
    while b!=0:
        a,b = b,a%b
    return a
def lcm(a,b):
    x = (a*b)//(gcd(a,b))
    return x
result = lcm(18,12)
print(result)
    