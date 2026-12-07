balance = 1000
print("-----Menu-----")
print("1.Check Balance")
print("2.Deposit Money")
print("3.Withdraw Money")
print("4.Exit")
choice = int(input("Enter your choice: "))
if choice==1:
    print(balance)
elif choice==2:
    deposit = int(input("Enter deposit amount: "))
    if deposit>0:
        balance +=deposit
        print(balance)
elif choice ==3:
    withdraw = int(input("Enter deposit amount: "))
    if withdraw>0:
        if withdraw<balance:
            balance -=deposit
            print(balance)
        else:
            print("Insufficient balance")
    else:
        print("invalid")
elif choice==4:
    print("Thankyou")
else:
    print("invalid")