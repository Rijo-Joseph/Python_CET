
class BankAccount:
    # Constructor
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    # Method to deposit money
    def deposit(self, amount):
        self.balance = self.balance + amount
        print("Amount deposited:", amount)

    # Method to withdraw money
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
            print("Amount withdrawn:", amount)
        else:
            print("Insufficient balance")

    # Method to display balance
    def display(self):
        print("Account Holder:", self.name)
        print("Current Balance:", self.balance)


# Create object
acc = BankAccount("Rijo", 5000)

acc.display()
acc.deposit(2000)
acc.withdraw(1000)
acc.display()
