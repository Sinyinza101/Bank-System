# Banking System

A command-line banking application built in Python using Object-Oriented Programming (OOP). Demonstrates polymorphism and class hierarchy through multiple account types with distinct rules and behaviours.

---

## Features

- Create savings and current accounts
- Deposit and withdraw funds
- Timestamped transaction history
- Interest calculation per account type
- Overdraft support for current accounts
- Minimum balance enforcement for savings accounts
- Duplicate account number prevention
- Input validation throughout

---

## How to Run

Make sure you have Python 3 installed, then run:

```bash
python banking_system.py
```

---

## Usage

Once the program starts, you will see a menu:

```
1. Create savings account
2. Create current account
3. Deposit
4. Withdraw
5. Check balance
6. View transactions
7. Calculate interest
8. Exit
```

Enter the number of your choice and follow the prompts.

---

## OOP Structure

| Class | Type | Responsibility |
|---|---|---|
| `BankAccount` | Parent | Core account logic — deposits, withdrawals, balance, history |
| `SavingsAccount` | Child | 5% interest, K500 minimum balance rule |
| `CurrentAccount` | Child | 2% interest, overdraft support |

---

## Account Rules

### Savings Account
- Interest rate: **5%**
- Minimum balance of **K500** must be maintained at all times

### Current Account
- Interest rate: **2%**
- Supports overdraft — can go below zero up to the set overdraft limit

---

## Key Concepts Demonstrated

- **Inheritance** — `SavingsAccount` and `CurrentAccount` extend `BankAccount`
- **Polymorphism** — both child classes implement `calculate_interest()` and `withdraw()` differently
- **Encapsulation** — each account manages its own balance and transaction history

---

## Known Limitations

- Data is not persisted between sessions
- No transfer functionality between accounts
- Single-file application with no database backend

---

## Author

Ernest — BSc Computer Science, Copperbelt University (CBU)
