class BankAccount:
    def __init__(self,balance):
        self.balance = balance
    def deposit(self,amount):
        self.balance+=amount
        print("Deposited:",amount)
    def withdrawl(self,amount):
        if amount<=0:
            print("Invalid amount")
        elif amount>self.balance:
            print("Insufficient Balance")
        else:
            self.balance -=amount
            print("Withdrawl:",amount)
    def display(self):
        print("Current Balance:",self.balance)
b = BankAccount(5000)
b.deposit(2000)
b.withdrawl(1000)
b.display()