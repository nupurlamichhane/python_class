class BankAccount:
    def __init__(self, name, account_number, balance=0):
        self.name = name
        self.account_number = account_number
        self.balance = balance
 
    def deposit(self, amount):
        self.balance = self.balance + amount
        print(f"NPR {amount} deposited into {self.account_number}. New balance: NPR {self.balance}")
 
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds")
        else:
            self.balance = self.balance - amount
            print(f"NPR {amount} withdrawn from {self.account_number}. New balance: NPR {self.balance}")
 
    def get_balance(self):
        print(f"{self.name} — Balance: NPR {self.balance}")
 
 
accounts_data = [
    ("Ramesh Thapa", "A001", 5000),
    ("Sunita Karki", "A002", 0),
    ("Bikash Rai", "A003", 12000),
]
 
account_objects = []
for name, acc_no, balance in accounts_data:
    account_objects.append(BankAccount(name, acc_no, balance))
 
 
def find_account(acc_no):
    for acc in account_objects:
        if acc.account_number == acc_no:
            return acc
    return None
 
 
find_account("A002").deposit(3000)
find_account("A003").withdraw(15000)   
find_account("A001").withdraw(2000)
 
print()
print("Final balances:")
for acc in account_objects:
    acc.get_balance()