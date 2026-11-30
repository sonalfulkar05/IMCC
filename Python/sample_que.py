# Q1. Class Creation and Constructor (4 Marks)
# Create a class named BankAccount to store customer account information.

# Define a constructor to initialize the following attributes:
# - Account number
# - Account holder name
# - Account type
# - Account balance
# Create an object with suitable values.

class BankAccount:
    def __init__(self,acc_no,name,type):
        print("Class created!")
        self.acc_no = acc_no
        self.name = name
        self.type = type
        self.__bal = 0
        
        
    # Define a method named display() to display all account details. Create two different bank account objects and display their information.
    def display(self):
        print("Account number: ",self.acc_no,"\nName: ",self.name,"\nType: ",self.type,)
    
# Q3. Getter, Setter and Encapsulation (4 Marks)
# The bank wants to prevent unauthorized or invalid modification of the account balance.

# Modify the BankAccount class to:
# - Declare balance as a private attribute.
# - Implement a getter method get_balance().
# - Implement a setter method set_balance().
# - Ensure that the balance cannot be set to a negative value.
# - Retain the previous balance if an invalid value is entered.    
    def set_bal(self,bal):
        try:
            if bal < 0 :
                raise ValueError("balance can not be negative")
        except ValueError as e:
            print(e)
        else:
            self.__bal = bal
    def get_bal(self):
        return self.__bal
# The bank wants to allow customers to perform deposits and withdrawals.

# Implement the following methods in the BankAccount class:
# Method	Functionality
# deposit(amount)	Adds money to the balance
# withdraw(amount)	Deducts money from the balance
# check_balance()	Displays the current balance

# Ensure that deposits and withdrawals are positive and that the withdrawal amount does not exceed the available balance.

    def deposit(self,amt):
        try:
            if amt < 0 :
                raise ValueError("cannot add negative amount")
        except ValueError as e:
            print(e)
        else: 
            self.__bal += amt
    def withdraw(self,amt):
        
        try:
            if amt > self.__bal:
                raise ValueError("not enough balance!")
        except ValueError as e:
            print(e)
        else:
            self.__bal -= amt
    def check_bal(self):
        print("balance:",self.__bal)
b = BankAccount(101,"sonal","savings")
b1 = BankAccount(102,"vansh","savings")
b.display()
b1.display()
b.set_bal(2000)
b1.set_bal(500)
(print(b.get_bal()))
b.deposit(300)
print(b.get_bal())
b.withdraw(100)
print(b.get_bal())
b.check_bal()