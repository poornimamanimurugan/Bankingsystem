import unittest
from decimal import Decimal

from src.services.bank import Bank
from src.exceptions.banking_exceptions import (
    AccountNotFoundError,
    InsufficientBalanceError,
    InvalidAmountError
)


class TestBankingSystem(unittest.TestCase):

    def setUp(self):
        self.bank = Bank()

        self.account = self.bank.create_account(
            "Mani",
            "5000.00"
        )

    def test_account_creation(self):

        self.assertEqual(
            self.account.holder_name,
            "Mani"
        )

        self.assertEqual(
            self.account.get_balance(),
            Decimal("5000.00")
        )

    def test_deposit(self):

        self.bank.deposit(
            self.account.account_number,
            "1000.00"
        )

        self.assertEqual(
            self.account.get_balance(),
            Decimal("6000.00")
        )

    def test_withdraw(self):

        self.bank.withdraw(
            self.account.account_number,
            "1000.00"
        )

        self.assertEqual(
            self.account.get_balance(),
            Decimal("4000.00")
        )

    def test_insufficient_balance(self):

        with self.assertRaises(InsufficientBalanceError):

            self.bank.withdraw(
                self.account.account_number,
                "10000.00"
            )

    def test_invalid_deposit(self):

        with self.assertRaises(InvalidAmountError):

            self.bank.deposit(
                self.account.account_number,
                "-500"
            )

    def test_invalid_account(self):

        with self.assertRaises(AccountNotFoundError):

            self.bank.get_account("9999")

    def test_transaction_history(self):

        self.bank.deposit(
            self.account.account_number,
            "1000"
        )

        self.bank.withdraw(
            self.account.account_number,
            "500"
        )

        history = self.account.get_transaction_history()

        self.assertEqual(len(history), 2)


if __name__ == "__main__":
    unittest.main()