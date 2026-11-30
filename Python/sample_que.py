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

    
    def check_bal(self):
        print("balance:",self.__bal)
        
#         Q5. Static Method and Transaction Validation (4 Marks)
# The bank wants a common validation method that can be used without creating a bank account object.

# Implement a static method named validate_amount(amount) that:
# - Returns True if the amount is greater than zero.
# - Returns False if the amount is zero or negative.
# - Can be called directly using the class name.
# - Is used inside deposit and withdrawal methods to validate transactions.
    @staticmethod
    def validate_amount(amount):
        if amount > 0:
            return True
        else:
            return False
    # def deposit(self,amt):
    #             try:
    #             if amt < 0 :
    #                 raise ValueError("cannot add negative amount")
    #         except ValueError as e:
    #             print(e)
    #         else: 
    #             self.__bal += amt
    #     def withdraw(self,amt):
            
    #         try:
    #             if amt > self.__bal:
    #                 raise ValueError("not enough balance!")
    #         except ValueError as e:
    #             print(e)
    #         else:
    #             self.__bal -= amt
#     Q6. Exception Handling (4 Marks)
# The bank wants to handle invalid transactions without terminating the application unexpectedly.

# Modify the withdrawal operation using exception handling.

# The program should:
# - Accept a withdrawal amount from the user.
# - Handle non-numeric input using ValueError.
# - Raise a ValueError if the amount is zero or negative.
# - Raise an exception if the withdrawal amount exceeds the available balance.
# - Use a finally block to display a transaction completion message.
    
    def deposit(self, amount):
        if self.validate_amount(amount):
            self.__bal += amount
            print("Deposit successful")
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if self.validate_amount(amount):
            if amount <= self.__bal:
                self.__bal -= amount
                print("Withdrawal successful")
            else:
                print("Insufficient balance")
        else:
            print("Invalid amount")
            
#     Q7. Module Usage and Class Method (4 Marks)
# The bank wants to automatically generate account numbers, record account opening dates and maintain a common bank name.

# Extend the BankAccount class to:
# - Use the random module to generate a random six-digit account number.
# - Use the datetime module to record the account opening date.
# - Create a class variable named bank_name.
# - Define a class method change_bank_name() to update the bank name for all accounts.
    
# b = BankAccount(101,"sonal","savings")
# b1 = BankAccount(102,"vansh","savings")
# b.display()
# b1.display()
# b.set_bal(2000)
# b1.set_bal(500)
# (print(b.get_bal()))
# b.deposit(300)
# print(b.get_bal())
# b.withdraw(100)
# print(b.get_bal())
# b.check_bal()
b = BankAccount(101, "sonal", "savings")

b.set_bal(10000)

b.deposit(5000)
b.withdraw(3000)
b.deposit(-500)

print("Final Balance:", b.get_bal())

print(BankAccount.validate_amount(500))
print(BankAccount.validate_amount(-500))
print(BankAccount.validate_amount(0))