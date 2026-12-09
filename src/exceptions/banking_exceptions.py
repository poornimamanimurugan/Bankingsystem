class BankingError(Exception):
    pass


class AccountNotFoundError(BankingError):
    pass


class InsufficientBalanceError(BankingError):
    pass


class InvalidAmountError(BankingError):
    pass