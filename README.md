# Python Banking System

## Project Overview

The Python Banking System is a console-based application developed using Python 3 and Object-Oriented Programming (OOP) principles.

The application allows users to create bank accounts, deposit money, withdraw money, check account balances and view transaction history.

## Features

- Create a new bank account.
- Generate a unique account number.
- Deposit money into an account.
- Withdraw money from an account.
- Check account balance.
- View transaction history.
- Handle invalid transactions and banking errors.
- Maintain separate account records.

## Technologies Used

- Python 3
- Object-Oriented Programming
- Decimal module
- Datetime module
- UUID module
- Exception Handling
- Unittest

## Project Architecture

The application follows a modular, layered design.

- Models: Account and Transaction classes.
- Services: Banking business logic.
- Exceptions: Custom banking exceptions.
- Presentation: Console-based user interface.
- Tests: Unit testing using unittest.

## OOP Concepts Implemented

1. Classes and Objects
2. Constructors
3. Instance Methods
4. Encapsulation
5. Inheritance
6. Composition
7. Exception Handling
8. Clean Code Principles

## Project Structure

```text
BankingSystem/
├── src/
│   ├── main.py
│   ├── models/
│   │   ├── account.py
│   │   └── transaction.py
│   ├── services/
│   │   └── bank.py
│   └── exceptions/
│       └── banking_exceptions.py
├── tests/
│   └── test_bank.py
├── docs/
│   └── design.md
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the project:

```bash
cd BankingSystem
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it on macOS/Linux:

```bash
source .venv/bin/activate
```

## Run the Application

```bash
python3 -m src.main
```

## Run Tests

```bash
python3 -m unittest discover -s tests -v
```

## Current Limitations

- Data is stored in memory.
- Account information is not retained after the application exits.
- No real banking or payment gateway integration.
- No authentication or authorization.

## Future Enhancements

- JSON or SQLite database integration.
- Account login and authentication.
- Savings and current account types.
- Interest calculation.
- Money transfers between accounts.
- Transaction reports.

## Disclaimer

This is an educational project developed for learning Python OOP concepts. It is not intended for real banking transactions.
