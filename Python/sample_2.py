# Scenario 1: College Library Management System
# Practice Question 1
#  MCA Python Practical


# A college wants to develop a simple Library Management System using Python.

# Create a program with the following requirements:

# 1. Classes and Objects
# - Create a Book class.
# - Accept book ID, title, author and price.
# - Use a constructor to initialize the values.
from book_utils import discount
from datetime import datetime
# import time
class Book:
    total_books = 0
    def __init__(self,B_id,title,author):
        self.B_id = B_id
        self.title = title
        self.author = author
        self.__price = 0
        Book.total_books += 1
        self.date = datetime.now()
    def set_price(self,val):
        try:
            if val <= 0:
                raise ValueError("Invalid price")
            if type(val) != int:
                raise TypeError("Price should be a number")
        except (ValueError,TypeError) as e:
            print(e)
        
        else:
            self.__price = val
    def get_price(self):
        return self.__price
    def display(self):
        print(self.B_id,self.title,self.author)
       
# 2. Encapsulation
# - Store the book price as a private variable.
# - Create getter and setter methods.
# - Price cannot be negative.
# - If an invalid price is entered, print an appropriate message.
# 3. Class and Instance Variables
# - Create a class variable total_books.
# - Increase it whenever a new book object is created.
# - Display the total number of books.
# 4. Inheritance
# - Create a ReferenceBook class inheriting from Book.
# - Add an additional attribute called department.
# - Override a method to display book details.
class ReferenceBook(Book):
    def __init__(self,B_id,title,author,dept):
        self.dept = dept
        super().__init__(B_id,title,author)
    def display(self):
        super().display()
        print(self.dept)
    
# 5. Exception Handling
# - Handle invalid numeric input using ValueError.
# - Use finally to print "Library operation completed".
# 6. Modules
# - Create a separate module called book_utils.py.
# - Write a function to calculate a discount on the book price.
# - Import and use that function in your main program.
# 7. Date and Time

# - Display the current date and time when a book is added.

# 8. Multithreading
# - Create two functions:
#   - issue_report() – waits 2 seconds and prints the issue report.
#   - return_report() – waits 3 seconds and prints the return report.
# - Execute both functions using two separate threads.
# Expected output (example)

# ```
# Book ID: 101
# Title: Python Programming
# Author: ABC
# Price: 500
# Book added successfully!

# Discounted Price: 450
# Date Added: 30-11-2026

# Total Books: 1

# Generating reports...
# Issue Report Generated
# Return Report Generated

# Library operation completed
# ```

# Output order may vary because of multithreading.
b1 = Book(101, "GOT", "George RR martin")
b2 = Book(102, "Atomic Habits", "james")
b3 = ReferenceBook(102, "Atomic Habits", "james","CS")
print(Book.total_books)
b3.display()
b1.set_price("")
print("discounted amount ",discount(b1.get_price(),10))
print(b1.date.strftime("%d-%m-%Y"))
print(b1.date.strftime("%H:%M:%S"))