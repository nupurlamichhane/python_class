
def atm_withdrawal(balance, daily_withdrawn, amount):
    daily_limit = 50000

    if amount % 500 != 0:
        print("Invalid amount. Must be a multiple of NPR 500.")
        return

    if amount > balance:
        print("Insufficient balance.")
        return

    if daily_withdrawn + amount > daily_limit:
        print("Daily withdrawal limit reached.")
        return

    balance -= amount
    print("Withdrawal successful.")
    print(f"Your current balance after withdrawal: NPR {balance}")

balance = int(input("Enter current account balance (NPR): "))
daily_withdrawn = int(input("Enter amount already withdrawn today (NPR): "))
amount = int(input("Enter withdrawal amount (NPR): "))

atm_withdrawal(balance, daily_withdrawn, amount)
