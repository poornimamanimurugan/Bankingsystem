from decimal import Decimal
from .transaction import Transaction


class BankAccount:

    def __init__(self, account_number, holder_name, initial_balance=Decimal("0.00")):

        self.account_number = account_number
        self.holder_name = holder_name
        self.__balance = Decimal(initial_balance)
        self.__transactions = []

    def deposit(self, amount):

        amount = Decimal(amount)

        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        self.__balance += amount

        transaction = Transaction(
            "DEPOSIT",
            amount,
            self.__balance
        )

        self.__transactions.append(transaction)

        return self.__balance

    def withdraw(self, amount):

        amount = Decimal(amount)

        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        if amount > self.__balance:
            raise ValueError("Insufficient balance")

        self.__balance -= amount

        transaction = Transaction(
            "WITHDRAWAL",
            amount,
            self.__balance
        )

        self.__transactions.append(transaction)

        return self.__balance

    def get_balance(self):
        return self.__balance

    def get_transaction_history(self):
        return self.__transactions

    def display_account(self):

        print("\n----- ACCOUNT DETAILS -----")
        print("Account Number:", self.account_number)
        print("Account Holder:", self.holder_name)
        print("Balance:", self.__balance)