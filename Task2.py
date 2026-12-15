
#Question 2: Employee Salary Management
#Concepts: Inheritance + Method Overriding + Polymorphism

#Create a parent class Employee with:
#Employee name
#Basic salary
#Method calculate_salary()

#Create three child classes:
#1. Developer
#Override calculate_salary(). 
#Add 20% bonus to basic salary.
#2. Manager
#Override calculate_salary().
#Add 30% bonus to basic salary.
#3. Intern
#Override calculate_salary().
#Add 2,000 to basic salary.

#Requirements:
#1. Create objects for all three employees.
#2. Store them in a list.
#3. Use a loop to call calculate_salary() for every employee.

class Employee:
    name= ""
    basic_salary=0
    def calculate_salary(self):
        return self.basic_salary
class Developer(Employee):
    def calculate_salary(self):
        salary = self.basic_salary + (self.basic_salary * 20 / 100)
        return salary
class Manager(Employee):
    def calculate_salary(self):
        salary = self.basic_salary + (self.basic_salary * 30 / 100)
        return salary
class Intern(Employee):
    def calculate_salary(self):
        salary = self.basic_salary + 2000
        return salary
    
mem1 = Developer()
mem1.name = "Arun"
mem1.basic_salary = 30000

mem2 = Manager()
mem2.name = "Kumar"
mem2.basic_salary = 50000

mem3 = Intern()
mem3.name = "Ravi"
mem3.basic_salary = 15000

employees = [mem1, mem2, mem3]

for mem in employees:
    print("Employee Name:", mem.name)
    print("Final Salary:", mem.calculate_salary())
