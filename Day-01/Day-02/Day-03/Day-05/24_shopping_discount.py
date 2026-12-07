n = int(input("Enter total purchase amount: "))
discount = 0
total = 0
if n<0:
    print("Invalid")
else:
    if n<=1000:
        discount = 0
        total = n
        print(n)
        print(discount)
        print(total)
    elif n>1000 and n<5000:
        discount = n*0.05
        total = n - discount
        print(n)
        print(discount)
        print(total)
    elif n>=5000 and n<10000:
        discount = n*0.1
        total =n-discount
        print(n)
        print(discount)
        print(total)
    elif n>=10000:
        discount = n*0.2
        total =n-discount
        print(n)
        print(discount)
        print(total)
