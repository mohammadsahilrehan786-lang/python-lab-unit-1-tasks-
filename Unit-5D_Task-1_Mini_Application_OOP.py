# Unit 5D - Task 1: Mini Application using OOP
# Simple Bank Account Management System

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposited:", amount)
        else:
            print("Enter a valid deposit amount")

    def withdraw(self, amount):
        if amount <= 0:
            print("Enter a valid withdrawal amount")
        elif amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    def display(self):
        print("Account holder:", self.owner)
        print("Balance:", self.__balance)

account = BankAccount("Anu", 1000)
account.display()
account.deposit(500)
account.withdraw(200)
account.display()
