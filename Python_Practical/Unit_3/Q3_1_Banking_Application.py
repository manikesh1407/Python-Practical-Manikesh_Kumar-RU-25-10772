

# Name: Manikesh Kumar
# Roll No: RU-25-10772
# Unit: 3
# Question: 3.1

class BankAccount:

    total_accounts = 0
    interest_rate = 5.0

    def __init__(self, account_number, name, balance=0):
        if not self.validate_account_number(account_number):
            raise ValueError("Invalid account number!")

        if balance < 0:
            raise ValueError("Initial balance cannot be negative!")

        self._account_number = account_number
        self.name = name
        self.__balance = balance
        self.transaction_history = []

        BankAccount.total_accounts += 1
        self.transaction_history.append(
            f"Account created with balance: {balance}"
        )

    # Static method
    @staticmethod
    def validate_account_number(account_number):
        return (
            isinstance(account_number, str)
            and account_number.isdigit()
            and len(account_number) == 10
        )

    # Deposit
    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be positive!")
            return

        self.__balance += amount
        self.transaction_history.append(
            f"Deposited: {amount}"
        )

        print("Deposit successful!")

    # Withdraw
    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be positive!")
            return

        if amount > self.__balance:
            print("Insufficient balance! Overdraft not allowed.")
            return

        self.__balance -= amount
        self.transaction_history.append(
            f"Withdrawn: {amount}"
        )

        print("Withdrawal successful!")

    # Transfer
    def transfer(self, receiver, amount):
        if receiver is self:
            print("Cannot transfer to the same account!")
            return

        if amount <= 0:
            print("Amount must be positive!")
            return

        if amount > self.__balance:
            print("Insufficient balance!")
            return

        self.__balance -= amount
        receiver.__balance += amount

        self.transaction_history.append(
            f"Transferred {amount} to {receiver._account_number}"
        )

        receiver.transaction_history.append(
            f"Received {amount} from {self._account_number}"
        )

        print("Transfer successful!")

    # Class method
    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            print("Interest rate cannot be negative!")
            return

        cls.interest_rate = new_rate
        print("Interest rate updated successfully!")

    # Display balance
    def check_balance(self):
        return self.__balance

    # Display account details
    def display_details(self):
        print("\nAccount Number:", self._account_number)
        print("Account Holder:", self.name)
        print("Balance:", self.__balance)
        print("Interest Rate:", BankAccount.interest_rate, "%")

    # Transaction history
    def show_history(self):
        print("\nTransaction History:")
        for transaction in self.transaction_history:
            print("-", transaction)


# Main Program
accounts = {}

while True:

    print("\n===== BANKING APPLICATION =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transfer Money")
    print("5. Check Balance")
    print("6. Update Interest Rate")
    print("7. Show Transaction History")
    print("8. Display Total Accounts")
    print("9. Exit")

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("Enter a valid choice!")
        continue

    if choice == 1:

        acc_no = input("Enter 10-digit account number: ")

        if not BankAccount.validate_account_number(acc_no):
            print("Invalid account number!")
            continue

        if acc_no in accounts:
            print("Account already exists!")
            continue

        name = input("Enter account holder name: ")

        try:
            balance = float(input("Enter initial balance: "))

            account = BankAccount(acc_no, name, balance)
            accounts[acc_no] = account

            print("Account created successfully!")

        except ValueError as e:
            print("Error:", e)

    elif choice in [2, 3, 4, 5, 7]:

        acc_no = input("Enter account number: ")

        if acc_no not in accounts:
            print("Account not found!")
            continue

        account = accounts[acc_no]

        if choice == 2:
            try:
                amount = float(input("Enter deposit amount: "))
                account.deposit(amount)
            except ValueError:
                print("Invalid amount!")

        elif choice == 3:
            try:
                amount = float(input("Enter withdrawal amount: "))
                account.withdraw(amount)
            except ValueError:
                print("Invalid amount!")

        elif choice == 4:
            receiver_no = input("Enter receiver account number: ")

            if receiver_no not in accounts:
                print("Receiver account not found!")
                continue

            try:
                amount = float(input("Enter transfer amount: "))
                account.transfer(accounts[receiver_no], amount)
            except ValueError:
                print("Invalid amount!")

        elif choice == 5:
            account.display_details()

        elif choice == 7:
            account.show_history()

    elif choice == 6:
        try:
            rate = float(input("Enter new interest rate: "))
            BankAccount.update_interest_rate(rate)
        except ValueError:
            print("Invalid rate!")

    elif choice == 8:
        print("Total Bank Accounts:", BankAccount.total_accounts)

    elif choice == 9:
        print("Thank you for using our bank!")
        break

    else:
        print("Invalid choice!")
