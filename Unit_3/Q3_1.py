# Name: Arjun Kumar Mahato
# Roll No: RU-25-10269
# Unit: 3
# Question: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_no, name, balance=0):
        if not self.validate_account(account_no):
            raise ValueError("Account number must contain 6 to 12 digits.")
        self._account_no = account_no
        self.name = name
        self.__balance = float(balance)
        self.history = ["Account opened"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account(account_no):
        return account_no.isdigit() and 6 <= len(account_no) <= 12

    @classmethod
    def update_interest_rate(cls, rate):
        cls.interest_rate = rate

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited " + str(amount))
            print("Deposit successful.")
        else:
            print("Amount must be positive.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient balance.")
        else:
            self.__balance -= amount
            self.history.append("Withdrawn " + str(amount))
            print("Withdrawal successful.")

    def transfer(self, other, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transferred " + str(amount))
            other.history.append("Received " + str(amount))
            print("Transfer successful.")
        else:
            print("Transfer failed. Check amount or balance.")

    def show(self):
        print("Account:", self._account_no)
        print("Name:", self.name)
        print("Balance:", self.__balance)
        print("Transactions:", self.history)


accounts = {}
while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer")
    print("5.Show account 6.Update interest rate 7.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        acc = input("Enter 6-12 digit account number: ")
        name = input("Enter name: ")
        try:
            if acc in accounts:
                print("Account already exists.")
            else:
                accounts[acc] = BankAccount(acc, name)
                print("Account created.")
        except ValueError as error:
            print(error)

    elif choice in ["2", "3", "5"]:
        acc = input("Enter account number: ")
        if acc not in accounts:
            print("Account not found.")
            continue
        if choice == "2":
            accounts[acc].deposit(float(input("Amount: ")))
        elif choice == "3":
            accounts[acc].withdraw(float(input("Amount: ")))
        else:
            accounts[acc].show()

    elif choice == "4":
        source = input("Sender account: ")
        target = input("Receiver account: ")
        amount = float(input("Amount: "))
        if source in accounts and target in accounts and source != target:
            accounts[source].transfer(accounts[target], amount)
        else:
            print("Check sender and receiver account numbers.")

    elif choice == "6":
        rate = float(input("New interest rate: "))
        if rate >= 0:
            BankAccount.update_interest_rate(rate)
            print("Interest rate updated:", BankAccount.interest_rate, "%")
        else:
            print("Rate cannot be negative.")

    elif choice == "7":
        print("Total accounts:", BankAccount.total_accounts)
        break
    else:
        print("Invalid choice.")
