n = int(input("Enter the units consumed: "))
total = 0
if n<0:
    print("Invalid input")
elif n<=100:
    total+=2*n
    print(total)
elif n>100 and n<=200:
    total +=(100*2) + (n-100)*3
    print(total)
elif n>200:
    total +=(100*2) + (100*3)+(n-200)*5
    print(total)