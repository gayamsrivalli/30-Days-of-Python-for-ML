age = int(input("Enter age: "))
if age<0:
    print("Invalid age")
else :
    if age<=5 :
        print("free")
    elif age>5 and age<=17:
        print("ticket price is 100")
    elif age >17 and age<=59 :
        print("ticket price is 200")
    else:
        print("ticket price is 120")