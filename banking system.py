class Account:
    def __init__(self, balance, acc):
        self.balance = balance
        self.account_no = acc

    # debit balance
    def debit(self, amount):
        self.balance -= amount
        print("RS.", amount, "was debited", self.get_balance())

    # credit balance
    def credit(self, amount): 
        self.balance += amount
        print("RS.", amount, "was credited", self.get_balance())
    
    # final balance
    def get_balance(self):
        return self.balance

acc1 = Account(5000, 1234567890)
print(acc1.balance)
print(acc1.account_no)
acc1.debit(1000)
acc1.credit(500)