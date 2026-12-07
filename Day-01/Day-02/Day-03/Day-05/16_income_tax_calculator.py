n = int(input("Enter annual income: "))
tax = 0
if n<0:
    print("Invalid Income")
elif n<=300000 :
    tax = 0
    print(tax)
elif n<=600000:
    tax = (n-300000)*0.05
    print(tax)
elif n<=900000:
    tax = (300000 * 0.05) + (n - 600000) * 0.10
    print(tax)
else:
    tax = (300000*0.05)+(300000*0.1)+(n-900000)*0.15
    print(tax)
