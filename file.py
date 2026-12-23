
class BankAccount:

    # Constructor
    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self.is_active = is_active
        self._history = []
        self.balance = balance

    # Getter
    @property #account.balance
    def balance(self):
        return self._balance

    # Setter
    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("حساب مسدود است")

        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")

        self._balance = value

    # Deposit
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ واریزی باید مثبت باشد")

        self.balance += amount
        self._history.append(f"Deposit: {amount}")

    # Compatibility with the spelling in phase 1
    def deposite(self, amount):
        self.deposit(amount)

    # Withdraw
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")

        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")

        self.balance -= amount
        self._history.append(f"Withdraw: {amount}")

    # Read-only history
    @property
    def history(self):
        return self._history.copy()

    # Magic methods for history
    def __len__(self):
        return len(self._history)
    # print(account)

    def __getitem__(self, index):
        return self._history[index]
    # account[0]= تراکنش اول , account[1] = تزاکمش دوم

   # Display account information
    def __str__(self):
        return f"حساب {self.owner} | موجودی: {self.balance} تومان"

    def __repr__(self):
        return f"BankAccount('{self.owner}', {self.balance})"

    # Compare accounts
    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance == other.balance

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance < other.balance

    # Add two accounts
    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        new_owner = self.owner + " & " + other.owner
        new_balance = self.balance + other.balance

        return BankAccount(new_owner, new_balance)

    # Add money using +=
    def __iadd__(self, amount):
        self.deposit(amount)
        return self
    # account += 100

    # Close account
    def close_account(self):
        self.is_active = False

    # Convert balance to float
    def __float__(self):
        return float(self.balance)

    # Check account status
    def __bool__(self):
        return self.is_active and self.balance > 0


# Main function
def main():

    # Create first account
    account = BankAccount("mobina", 800)

    print("Account information:")
    print(account)

    # Deposit and withdraw
    account.deposit(200)
    account.withdraw(100)

    print("\nTransaction history:")
    print(account.history)

    print("Number of transactions:", len(account)) #2

    # Access first transaction
    print("First transaction:", account[0]) #200

    # Test negative balance
    try:
        account.balance = -500
    except ValueError as error:
        print("Error:", error)

    # Create second account
    acc2 = BankAccount("nila", 300)

    # Compare accounts
    print("\nAre accounts equal?", account == acc2)
    print("Is first account greater?", account > acc2)

    # Add two accounts
    acc3 = account + acc2

    print("\nNew account:")
    print(acc3) #1200

    # Test +=
    account += 100
    print("\nAfter += 100:")
    print(account) #1000

    # Convert balance to float
    print("\nFloat balance:", float(account)) #1000.0

    # Close account
    account.close_account()

    # Try to deposit into closed account
    try:
        account.deposit(500)
    except ValueError as error:
        print("Error:", error)

    # Check Boolean status
    if account:
        print("Account is active")
    else:
        print("Account is inactive or has no balance")


# Run program
if __name__ == "__main__":
    main()
