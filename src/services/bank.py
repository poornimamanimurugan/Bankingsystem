from decimal import Decimal

from src.models.account import BankAccount
from src.exceptions.banking_exceptions import (
    AccountNotFoundError,
    InsufficientBalanceError,
    InvalidAmountError
)


class Bank:

    def __init__(self):
        self.accounts = {}
        self.next_account_number = 1001

    def create_account(self, holder_name, initial_balance="0.00"):

        if not holder_name.strip():
            raise ValueError("Account holder name cannot be empty")

        balance = Decimal(initial_balance)

        if not balance.is_finite() or balance < 0:
            raise InvalidAmountError("Invalid initial balance")

        account_number = str(self.next_account_number)

        account = BankAccount(
            account_number,
            holder_name,
            balance
        )

        self.accounts[account_number] = account
        self.next_account_number += 1

        return account

    def get_account(self, account_number):

        if account_number not in self.accounts:
            raise AccountNotFoundError("Account not found")

        return self.accounts[account_number]

    def deposit(self, account_number, amount):

        account = self.get_account(account_number)

        try:
            return account.deposit(amount)
        except ValueError as error:
            raise InvalidAmountError(str(error)) from error

    def withdraw(self, account_number, amount):

        account = self.get_account(account_number)

        try:
            return account.withdraw(amount)
        except ValueError as error:
            if str(error) == "Insufficient balance":
                raise InsufficientBalanceError(str(error)) from error

            raise InvalidAmountError(str(error)) from error

    def display_all_accounts(self):

        if not self.accounts:
            print("No accounts available")
            return

        for account in self.accounts.values():
            account.display_account()