from datetime import datetime  # used to generate timestamps for transactions

accounts = []  # list to store all bank account objects


class BankAccount:
    def __init__(self,balance,account_number,owner):
        # initialize core account attributes
        self.account_number = account_number
        self.owner = owner
        self.balance = balance
        self.transaction_history = []  # stores all transactions
        
    def deposit(self,amount):
        # add amount to balance and log transaction with timestamp
        self.balance += amount
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transaction_history.append(
            f"[{timestamp}] Deposited: K{amount:.2f} | Balance: K{self.balance:.2f}"
        )
        print(f"Successfully deposited K{amount:.2f}. New balance: K{self.balance:.2f}")
        
    def withdraw(self,amount):
        # allow withdrawal only if enough balance is available
        if amount <= self.balance:
            self.balance -= amount
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.transaction_history.append(
                f"[{timestamp}] Withdrawn: K{amount:.2f} | Balance: K{self.balance:.2f}"
            )
        
            print(f"You have withdrawn {amount:.2f}, your new balance is K{self.balance:.2f}")
        else:
            print("You have insufficient balance to perform this transaction")
            
    def get_balance(self):
        # display current balance
        print(f" your current balance is k{self.balance:.2f}")
        
    def get_transactions(self):
        # display all transaction history
        if not self.transaction_history:
            print("No transactions yet.")
            return
        for transaction in self.transaction_history:
            print(transaction)
            
    def __str__(self):
        # string representation of account
        return(f"Owner: {self.owner} | Account number: {self.account_number} Account balance: K{self.balance:.2f}")


class SavingsAccount(BankAccount):
    def __init__(self,balance,account_number,owner):
        # inherit base account and set savings-specific interest rate
        super().__init__(balance,account_number,owner)
        self.interest_rate = 0.05
        
    def calculate_interest(self):
        # return interest only if balance is positive
        if self.balance <= 0:
            return 0
        return self.balance * self.interest_rate

    def withdraw(self, amount):
        # block invalid withdrawal amounts
        if amount <= 0:
            print("Invalid withdrawal amount.")
            return
        # enforce minimum balance rule (K500 must remain)
        if self.balance < amount + 500:
            print(f"Balance is low, you can not withdraw K{amount}, book minimum balance is k500. ")
            return
        super().withdraw(amount)  # call base withdrawal logic
        

class CurrentAccount(BankAccount):
    def __init__(self,overdraft_limit,balance,account_number,owner):
        # inherit base account and add overdraft capability
        super().__init__(balance,account_number,owner)
        self.interest_rate = 0.02
        self.overdraft_limit = overdraft_limit  # maximum allowed overdraft
    
    def calculate_interest(self):
        # return interest only if balance is non-negative
        if self.balance < 0:
            return 0
        return self.balance*self.interest_rate

    def withdraw(self, amount):
        # allow withdrawal within overdraft limit
        if amount > self.balance + self.overdraft_limit:
            print("Withdraw failed. you have exceeded your overdraft limit")
            return
        self.balance -= amount
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transaction_history.append(
            f"[{timestamp}] Withdrawn: K{amount:.2f} | Balance: K{self.balance:.2f}"
        )
        print(f"Successfully withdrawn K{amount:.2f}. New balance: K{self.balance:.2f}")
        

def find_account(account_number, accounts):
    # search for account by account number
    for account in accounts:
        if account.account_number == account_number:
            return account
    print("Account not found.")
    return None


def get_valid_amount(prompt):
    # safely get a valid positive number from user
    try:
        amount = float(input(prompt))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return None
        return amount
    except ValueError:
        print("Invalid input. Enter a number.")
        return None


def account_exists(account_number, accounts):
    # check if account number already exists
    for acc in accounts:
        if acc.account_number == account_number:
            return True
    return False


def get_valid_string(prompt):
    # ensure input is not empty
    value = input(prompt).strip()
    if not value:
        print("Input cannot be empty.")
        return None
    return value


# main program loop (menu system)
while True:
    print("1. Create savings account")
    print("2. Create current account")
    print("3. Deposit")
    print("4. Withdraw")
    print("5. Check balance")
    print("6. View transactions")
    print("7. Calculate interest")
    print("8. Exit")

    option = input("option: ")
    
    if option == '1':
        # create savings account with validation
        account_number = input("Enter account number: ")
        owner = get_valid_string("Enter owner name: ")
        if not owner:
            continue
        balance = float(input("Enter opening balance: "))
        if account_exists(account_number, accounts):
            print("Account number already exists.")
        else:
            account = SavingsAccount(balance, account_number, owner)
            accounts.append(account)
            
    elif option == '2':
        # create current account
        account_number = input("Enter account number: ")
        owner = input("Enter account name: ")
        if not owner:
            continue
        balance = float(input("Enter opening balance: "))
        overdraft_limit = float(input("Enter overdraft: "))
        
        if account_exists(account_number,accounts):
            print("Account already exists.")
        else:
            account = CurrentAccount(overdraft_limit,balance,account_number,owner)
            accounts.append(account)
        
    elif  option == '3':
        # deposit operation
        account_number = input("Enter account number: ")
        account = find_account(account_number,accounts)
        if account:
            amount = get_valid_amount("Enter deposit amount: ")
            if amount:
                account.deposit(amount)
        else:
            print(f"Account with account number {account_number} does not exist")
            
    elif  option == '4':
        # withdrawal operation
        account_number = input("Enter account number: ")
        account = find_account(account_number,accounts)
        if account:
            amount = float(input("Enter amount to withdraw: "))
            account.withdraw(amount)
        else:
            print(f"Account with account number {account_number} does not exist")
            
    elif  option == '5':
        # check balance
        account_number = input("Enter account number: ")
        account = find_account(account_number,accounts)
        if account:
            account.get_balance()
        else:
            print(f"Account with account number {account_number} does not exist")
            
    elif  option == '6':
        # view transaction history
        account_number = input("Enter account number: ")
        account = find_account(account_number,accounts)
        if account:
            account.get_transactions()
        else:
            print(f"Account with account number {account_number} does not exist")
            
    elif  option== "7":
        # calculate and display interest
        account_number = input("Enter account number: ")
        account = find_account(account_number,accounts)
        if account:
            interest = account.calculate_interest()
            print(f"Interest: K{interest:.2f}")
        else:
            print(f"Account with account number {account_number} does not exist")
            
    elif  option == "8":
        break  # exit program

    else:
        print('enter an option on the menu')