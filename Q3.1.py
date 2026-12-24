# Name: Bharti Yadav
# Roll Number: 10381
# Unit: 3
# Question Number: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_number, name, balance=0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Invalid account number")

        self.account_number = account_number  # Protected-style attribute
        self.name = name
        self.__balance = balance              # Private attribute
        self.transaction_history = []

        BankAccount.total_accounts += 1
        self.transaction_history.append(
            f"Account opened with balance Rs. {balance}"
        )

    @staticmethod
    def validate_account_number(account_number):
        return str(account_number).isdigit() and len(str(account_number)) == 10

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
            return

        self.__balance += amount
        self.transaction_history.append(f"Deposited Rs. {amount}")
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient balance. Overdraft not allowed.")
        else:
            self.__balance -= amount
            self.transaction_history.append(f"Withdrawn Rs. {amount}")
            print("Withdrawal successful.")

    def transfer(self, receiver, amount):
        if amount <= 0:
            print("Amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient balance for transfer.")
        elif receiver == self:
            print("Cannot transfer to the same account.")
        else:
            self.__balance -= amount
            receiver.__balance += amount

            self.transaction_history.append(
                f"Transferred Rs. {amount} to {receiver.account_number}"
            )
            receiver.transaction_history.append(
                f"Received Rs. {amount} from {self.account_number}"
            )
            print("Transfer successful.")

    def apply_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        self.__balance += interest
        self.transaction_history.append(
            f"Interest added: Rs. {interest:.2f}"
        )

    def display(self):
        print("\nAccount Number:", self.account_number)
        print("Account Holder:", self.name)
        print("Balance: Rs.", self.__balance)

    def show_history(self):
        print("\nTransaction History:")
        for transaction in self.transaction_history:
            print("-", transaction)

    @classmethod
    def update_interest_rate(cls, rate):
        if rate >= 0:
            cls.interest_rate = rate
            print("Interest rate updated.")
        else:
            print("Interest rate cannot be negative.")


accounts = {}

while True:
    print("\n===== BANKING SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer Money")
    print("5. Display Account")
    print("6. Show Transaction History")
    print("7. Update Interest Rate")
    print("8. Apply Interest")
    print("9. Total Accounts")
    print("10. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        acc_no = input("Enter 10-digit account number: ")

        if acc_no in accounts:
            print("Account already exists.")
            continue

        name = input("Enter account holder name: ")

        try:
            balance = float(input("Enter opening balance: "))
            if balance < 0:
                print("Balance cannot be negative.")
                continue

            accounts[acc_no] = BankAccount(acc_no, name, balance)
            print("Account created successfully.")

        except ValueError as error:
            print("Error:", error)

    elif choice == "2":
        acc_no = input("Enter account number: ")

        if acc_no in accounts:
            try:
                amount = float(input("Enter deposit amount: "))
                accounts[acc_no].deposit(amount)
            except ValueError:
                print("Enter a valid amount.")
        else:
            print("Account not found.")

    elif choice == "3":
        acc_no = input("Enter account number: ")

        if acc_no in accounts:
            try:
                amount = float(input("Enter withdrawal amount: "))
                accounts[acc_no].withdraw(amount)
            except ValueError:
                print("Enter a valid amount.")
        else:
            print("Account not found.")

    elif choice == "4":
        sender = input("Enter sender account number: ")
        receiver = input("Enter receiver account number: ")

        if sender in accounts and receiver in accounts:
            try:
                amount = float(input("Enter transfer amount: "))
                accounts[sender].transfer(accounts[receiver], amount)
            except ValueError:
                print("Enter a valid amount.")
        else:
            print("One or both accounts not found.")

    elif choice == "5":
        acc_no = input("Enter account number: ")

        if acc_no in accounts:
            accounts[acc_no].display()
        else:
            print("Account not found.")

    elif choice == "6":
        acc_no = input("Enter account number: ")

        if acc_no in accounts:
            accounts[acc_no].show_history()
        else:
            print("Account not found.")

    elif choice == "7":
        try:
            rate = float(input("Enter new interest rate (%): "))
            BankAccount.update_interest_rate(rate)
        except ValueError:
            print("Enter a valid rate.")

    elif choice == "8":
        acc_no = input("Enter account number: ")

        if acc_no in accounts:
            accounts[acc_no].apply_interest()
            print("Interest applied successfully.")
        else:
            print("Account not found.")

    elif choice == "9":
        print("Total accounts:", BankAccount.total_accounts)

    elif choice == "10":
        print("Thank you for using the banking system.")
        break

    else:
        print("Invalid choice. Please try again.")