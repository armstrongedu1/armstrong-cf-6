class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def __repr__(self):
        return "Account Balance: {}".format(self.balance)

    def deposit(self, amount):
        self.balance += amount


acc = BankAccount(0)
acc.deposit(int(input()))
print(acc)
