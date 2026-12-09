from decimal import Decimal


class Transaction:

    def __init__(self, transaction_type, amount, balance_after):

        self.transaction_type = transaction_type
        self.amount = Decimal(amount)
        self.balance_after = Decimal(balance_after)

    def display(self):

        print("Type:", self.transaction_type)
        print("Amount:", self.amount)
        print("Balance After:", self.balance_after)
