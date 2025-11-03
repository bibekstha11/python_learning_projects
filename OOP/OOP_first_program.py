# class BankAccount:
#     def __init__(self, owner, balance):
#         self.owner = owner
#         self.balance = balance  # public attribute

# # Create account
# acc = BankAccount("Bibek", 1000)

# # External code can directly modify balance
# acc.balance = -5000   # ❌ logically wrong
# acc.owner = "Anmol"
# print(acc.balance)    # -5000
# print(acc.owner)

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance   # protected variable Here, single underscore is used for protected variable conventionally.

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            print(f"Deposited {amount}")
        else:
            print("Deposit must be positive")

    def withdraw(self, amount):
        if 0 < amount <= self._balance:
            self._balance -= amount
            print(f"Withdrew {amount}")
        else:
            print("Insufficient funds or invalid amount")

    def get_balance(self): 
        return self._balance
    '''
    here self._balance is protected variable. 
    So get_balance() is used to get self._balance safely 
    '''

bibek = BankAccount("bibek", 5000)
bibek.deposit(2000)
bibek.withdraw(1000)
print(bibek.get_balance())

