from decimal import Decimal, InvalidOperation

from src.services.bank import Bank
from src.exceptions.banking_exceptions import BankingError


def display_menu():

    print("\n========== PYTHON BANKING SYSTEM ==========")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Transaction History")
    print("6. Display All Accounts")
    print("7. Exit")


def main():

    bank = Bank()

    while True:

        display_menu()

        choice = input("Enter your choice: ").strip()

        try:

            if choice == "1":

                name = input("Enter account holder name: ")
                balance = input("Enter initial balance: ")

                account = bank.create_account(name, balance)

                print("\nAccount created successfully!")
                print("Account Number:", account.account_number)

            elif choice == "2":

                account_number = input("Enter account number: ")
                amount = Decimal(input("Enter deposit amount: "))

                balance = bank.deposit(account_number, amount)

                print("Deposit successful!")
                print("Updated Balance:", balance)

            elif choice == "3":

                account_number = input("Enter account number: ")
                amount = Decimal(input("Enter withdrawal amount: "))

                balance = bank.withdraw(account_number, amount)

                print("Withdrawal successful!")
                print("Updated Balance:", balance)

            elif choice == "4":

                account_number = input("Enter account number: ")

                account = bank.get_account(account_number)

                print("Current Balance:", account.get_balance())

            elif choice == "5":

                account_number = input("Enter account number: ")

                account = bank.get_account(account_number)

                transactions = account.get_transaction_history()

                if not transactions:
                    print("No transactions found")

                for transaction in transactions:
                    print("\n-----------------------")
                    transaction.display()

            elif choice == "6":

                bank.display_all_accounts()

            elif choice == "7":

                print("Thank you for using our Banking System!")
                break

            else:

                print("Invalid choice. Please try again.")

        except (BankingError, ValueError, InvalidOperation) as error:

            print("Operation failed:", error)


if __name__ == "__main__":
    main()