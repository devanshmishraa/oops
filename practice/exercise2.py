class BankAccount:

    def __init__(self,balance=0):
        # now if the user gives the input for initial balance when initializing 
        # the object that will be the initial balance else initial balance will be zero
        self.balance = balance

    #__str__ method will return the output
    def __str__(self):
        return f"current balance is {self.balance}"
    """
        Objects should not handle user interaction.
    The class should only contain logic, not input/output.
    Input should be handled outside the class."""

    def deposit(self,amount):
        if amount > 0:
            self.balance = self.balance + amount
            print(f"Deposited: {amount}")
            updated_balance = self.balance
            print(f"updated_balance: {updated_balance}")

        else:
            print("amount should be greater than 0")
    def withdraw(self,amount):
        if 0 < amount <= self.balance :
            self.balance = self.balance - amount
            print(f"withdrawn: {amount}")
            updated_balance =self.balance
            print(f"updated balance: {updated_balance}")

        else:
            print("Insufficient fund")


sbi = BankAccount()

sbi.deposit(5000)
print(sbi)


