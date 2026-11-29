
class BankAccount:

    def __init__(self, account_holder, account_number, balance):
        self.account_holder = account_holder       # Public
        self._account_number = account_number      # Protected
        self.__balance = balance                   # Private

    # Private method
    def __update_balance(self, amount):
        self.__balance += amount

    # Public method
    def deposit(self, amount):
        if amount > 0:
            self.__update_balance(amount)
            print("Amount deposited successfully")
        else:
            print("Invalid deposit amount")  

    # Public method
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")
        elif amount <= self.__balance:
            self.__update_balance(-amount)
            print("Withdrawal successful")
        else:
            print("Insufficient balance")

    # Public method
    def show_account_details(self):
        print("Account Holder:", self.account_holder)
        print("Account Number:", self._account_number)
        print("Balance:", self.__balance)

    def check_balance(self):
        print("Current Balance:", self.__balance)

    def close_account(self):
        self.__balance = 0
        print("Account closed successfully")


# Child class
class SavingsAccount(BankAccount):

    def __init__(self, account_holder, account_number, balance, interest_rate):
        super().__init__(account_holder, account_number, balance)
        self.interest_rate = interest_rate

    def apply_interest(self):
        interest = self._BankAccount__balance * self.interest_rate / 100
        self.deposit(interest)
        print("Interest Applied:", interest)


# Creating object
account = BankAccount("Azhar", 123456, 10000)

# Accessing attributes
print("Holder:", account.account_holder)
print("Account Number:", account._account_number)

# Accessing private attribute
# print(account.__balance)  # AttributeError

# Accessing private attribute using name mangling
print("Private Balance:", account._BankAccount__balance)

print("-------------------")

# Deposit and withdrawal
account.deposit(2000)
account.withdraw(3000)

# Checking account details
account.show_account_details()
account.check_balance()

print("-------------------")

# Creating Savings Account
saving = SavingsAccount("Azhar", 987654, 20000, 5)

saving.show_account_details()
saving.apply_interest()
saving.check_balance()

print("-------------------")

# Closing account
account.close_account()
account.check_balance()
