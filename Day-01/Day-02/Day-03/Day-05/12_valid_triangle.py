print("Enter three sides of triangle: ")
a = int(input("Enter 1st side: "))
b = int(input("Enter 2nd side: "))
c = int(input("Enter 3rd side: "))
if a>0 and b>0 and c>0 :
    if a+b>c and a+c>b and b+c>a :
        print("It is a valid triangle")
    else:
        print("Triangle is invalid")
else:
    print("no side in triangle is zero")