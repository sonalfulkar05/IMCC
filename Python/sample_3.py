# Scenario 2: Employee Payroll Management System
# MCA Python Practical
# Intermediate

# A company wants to develop an Employee Payroll Management System to maintain employee records, calculate salaries and generate payroll reports.
# Problem statement
# Develop a Python program with the following requirements:

# 1. Classes and Objects
# - Create an Employee class.
# - Accept employee ID, name, department and basic salary.
# - Initialize attributes using a constructor.
# 2. Encapsulation
# - Store salary as a private variable.
# - Create getter and setter methods.
# - Salary cannot be negative.
# - If a string is entered instead of a number, raise an appropriate exception.
# 3. Class Variables
# - Maintain a count of total employees.
# - Increment the count whenever a new employee is registered.
class company:
    total_emp = 0
    def __init__(self,emp_id,emp_name,dept):
        self.emp_id = emp_id
        self.emp_name = emp_name
        self.dept = dept
        self.__sal = 0
        company.total_emp +=1
    def set_sal(self,val):
        try:
            if val <= 0:
                raise ValueError("Invalid salary")
            if type(val) != int:
                raise TypeError("salary cannot be string")
        except ValueError as e:
            print(e)
        except TypeError as t:
            print(t)
        else:
            self.__sal = val
    def get_sal(self):
        return self.__sal  
    def display(self):
        print(self.emp_id,self.emp_name,self.dept)
    # 5. Exception Handling
# - Handle invalid salary input.
# - Handle division by zero while calculating average salary.
# - Use finally to print "Payroll processing completed".    
    def __add__(self,other):
        return self.__sal + other.__sal
    
        
            
    
# 4. Inheritance
# - Create a Manager class inheriting from Employee.
# - Add an additional attribute called bonus.
# - Override the salary display method to include the bonus.
class manager(company):
    def __init__(self,emp_id,emp_name,dept,bonus):
        self.bonus = bonus
        super().__init__(emp_id,emp_name,dept)   
    def display(self):
        super().display()   
        print(self.bonus)  



# 6. User-defined Module
# - Create salary_utils.py.
# - Write a function to calculate annual salary.
# - Import and use that function in your main program.
# 7. File Handling
# - Store employee details in employees.txt.
# - Append new employee details instead of overwriting existing records.
# - Read and display all employee records.
# 8. Multithreading
# Create two functions:
# - generate_salary_report() – waits 2 seconds and prints "Salary report generated".
# - generate_employee_report() – waits 3 seconds and prints "Employee report generated".
# Execute both using separate threads.

# 9. Date and Time

# - Display the current date and time when an employee is registered.
# Expected output (sample)
# ```
# Employee added successfully!
# Employee added successfully!

# Employee Details:
# ID: 101
# Name: Rahul
# Department: IT
# Basic Salary: 30000
# Annual Salary: 360000

# Manager Details:
# ID: 102
# Name: Amit
# Department: HR
# Basic Salary: 50000
# Bonus: 10000
# Total Salary: 60000

# Total Employees: 2

# Employee records saved successfully!```






c1 = company(101,"sonal","IT")
c1.set_sal(100)
c1.display()
print(c1.get_sal())
print(company.total_emp)
c2 = manager(101,"sonal","IT",10000)
c2.set_sal(2000)
c2.display()
try:
    avg = (c1 + c2) / company.total_employees
    print("Average Salary:", avg)

except ZeroDivisionError:
    print("No employees registered")

finally:
    print("Payroll processing completed")