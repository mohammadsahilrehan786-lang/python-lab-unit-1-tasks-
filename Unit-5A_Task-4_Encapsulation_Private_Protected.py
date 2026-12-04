# Unit 5A - Task 4: Encapsulation using Private and Protected Attributes

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self._branch = "Main"
        self.__balance = balance

    def get_balance(self):
        return self.__balance

account = BankAccount("Sita", 1000)

print("Owner:", account.owner)
print("Branch:", account._branch)
print("Balance:", account.get_balance())
