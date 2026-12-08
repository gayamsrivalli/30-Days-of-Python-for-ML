a = int(input("Enter num1: "))
b = int(input("Enter num2: "))
x = a
y = b
while b != 0:
    a, b = b, a % b
gcd = a
if x==0 or y==0:
    lcm=0
else:
    lcm = abs(x*y)//gcd
print("LCM:",lcm)