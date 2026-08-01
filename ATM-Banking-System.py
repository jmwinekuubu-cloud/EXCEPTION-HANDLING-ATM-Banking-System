class InsufficientFundsError(Exception):
    pass


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        try:
            if amount < 0:
                raise ValueError("Deposit amount cannot be negative")
            self.balance += amount
            print("Deposited", amount, "New balance:", self.balance)
        except ValueError as e:
            print("Error:", e)

    def withdraw(self, amount):
        try:
            if amount <= 0:
                raise ValueError("Withdrawal amount must be greater than zero")
            if amount > self.balance:
                raise InsufficientFundsError("Not enough balance for this withdrawal")
            self.balance -= amount
            print("Withdrew", amount, "New balance:", self.balance)
        except ValueError as e:
            print("Error:", e)
        except InsufficientFundsError as e:
            print("Error:", e)

    def check_balance(self):
        print(self.owner, "balance:", self.balance)
        return self.balance