'''
#creating a bottle....
class Bottle():
    def __init__ (self,colour,capacity):
        self.colour=colour
        self.capacity=capacity
        print("colour",colour)
        print("capacity",capacity)
        
        
bottle1=Bottle("green",2)
bottle2=Bottle("blue",3)
print(bottle1)
print(bottle1.colour)
print(bottle2)
print(bottle2.colour)



#create a student class
class student():
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks
        print("name :",name)
        print("age :",age)
        print("marks :",marks)
student1=student("bharath",23,78)
student2=student("madhu",25,99)
student3=student("lulu",29,929)

# employess data CALLING OUT SIDE PARTICULARLY WHAT WE WANT

class employee():
    def __init__(self,name,age,salary):
        self.name=name
        self.age=age
        self.salary=salary
employee1=employee("bharath",23,3000)
employee2=employee("ravi",25,40000)
employee3=employee("madhu",27,35000)
print(employee1.salary)

# without init create employeee table...
class employee():
    pass
employee1=employee()
employee1.name="bharath"
employee1.age=23
employee1.salary=10000
employee2=employee()
employee2.name="madhu"
employee2.age=23
employee2.salary=10000
employee3=employee()
employee3.name="ytrath"
employee3.age=23
employee3.salary=10000
print(employee1.name,employee1.age,employee1.salary)
print(employee2.name,employee2.age,employee2.salary)

# PRINTING INSIDE THE FUNCTION.....
class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks
        print("name :",name)
        print("age",age)
        print("marks",marks)

student1 = Student("Bharath", 23, 78)
student2 = Student("Ravi", 24, 92)
student3 = Student("Madhu", 22, 85)
print(student1)
print(student1.name)

# using display method...and id method
class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print("name :",self.name)
        print("age :",self.age)
        
student1=student("bharath",23)
student2=student("madhu",24)
student1.display()    
student2.display()


# single level inheritance..
class Employee:
    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary

    def display_employee(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Salary:", self.salary)


class Developer(Employee):
    def __init__(self, name, age, salary, language):
        super().__init__(name, age, salary)
        self.language = language

    def display_developer(self):
        print("Programming Language:", self.language)


developer1 = Developer("Bharath", 23, 50000, "Python")

developer1.display_employee()
developer1.display_developer()
#using multilevel inheritance...
class Employee:
    def __init__(self,name,age,language,salary):
        self.name=name
        self.age=age
        self.language=language
        self.salary=salary
    def display_employee(self):
        print("name",self.name)
        print("age",self.age)
class Developer(Employee):
    pass
    def display_developer(self):
        print("language",self.language)
class SeniorDeveloper(Developer):
    pass
    def display_senior(self):
        print("salary",self.salary)
obj=SeniorDeveloper("bharath",'23',"python",'salary')
obj.display_employee()
obj.display_developer()
obj.display_senior()

# hierarchy inheritance...
class Employee:
    def __init__(self,name,age,salary):
        self.name=name
        self.age=age
        self.salary=salary
    def display_employee(self):
        print("name :",self.name)
        print("age :",self.age)
        print("salary :",self.salary)
class Tester(Employee):
    def __init__(self,name,age,salary,testing_tool):
        super().__init__(name,age,salary)
        self.testing_tool=testing_tool
    def display_tester(self):
        print("testing tool :",self.testing_tool)
class developer(Employee):
    def __init__(self,name,age,salary,language):
        super().__init__(name,age,salary)
        self.language=language
    def display_developer(self):
        print("language :",self.language)
tester1=Tester("bharath",23,10000,"Selinium")
developer1=developer("madhu",24,44444,"java")
tester1.display_employee()
tester1.display_tester()
developer1.display_employee()
developer1.display_developer()

#multiple level inheritance...
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_employee(self):
        print("Name:", self.name)
        print("Salary:", self.salary)


class Programmer:
    def __init__(self, language):
        self.language = language

    def display_language(self):
        print("Language:", self.language)


class Developer(Employee, Programmer):
    def __init__(self, name, salary, language):
        Employee.__init__(self, name, salary)
        Programmer.__init__(self, language)


developer1 = Developer("Bharath", 50000, "Python")

developer1.display_employee()
developer1.display_language()

class Employee:
    def work(self):
        print("Employee")

class Developer(Employee):
    def code(self):
        print("Developer")

class Tester(Employee):
    def test(self):
        print("Tester")

developer1 = Developer()
tester1 = Tester()

developer1.work()
developer1.code()

tester1.work()
tester1.test()
class A:
    def show_a(self):
        print("A")

class B(A):
    def show_b(self):
        print("B")

class C(B):
    def show_c(self):
        print("C")

obj = C()

obj.show_a()
obj.show_b()
obj.show_c()


# hierarchal inheritance
class Parent:
    def fun1(self):
        print("this is parent class")
class child1(Parent):
    def fun2(self):
        print("this is child1 class")
class child2(Parent):
    def fun3(self):
        print("this is child2 class")

obj=child2()
obj.fun1()
obj.fun3()

#bank problem...
class Account:
    def __init__(self,name,account_number,balance):
        self.name=name
        self.account_number=account_number
        self.balance=balance
    def display(self):
        print("name :",self.name)
        print("account_number :",self.account_number)
        print("balance :",self.balance)
    def deposit(self,amount):
        self.balance=self.balance+amount
        print("deposit Amount :",amount)
        print("new balance :",self.balance)
    def withdraw(self,amount):
        if amount<self.balance:
            self.balance=self.balance-amount
            print("withdraw amount :",amount)
            print("new balance :",self.balance)
        else:
            print("Insufficient balance")
account1=Account("bharath",101,50000)
account2=Account("Ravi",102,30000)
for i in range(5):
    print("-------------Account1---------")
    account1.display()
    account1.deposit(5000)
    account1.withdraw(10000)
    print()
print("-------------Account2---------")
account2.display()
account2.deposit(2000)
account2.withdraw(50000)

#polymorphism
# method over loading..
#same class
class Calci:
    def add(self,a,b):
        return a+b
    def add(self,a,b,c=1):
        return a+b+c
obj=Calci()
print(obj.add(2,2))
print(obj.add(2,2,2))
#method overriing
# two differnt classe..
class One:
    def display(self):
        print("first class")
class Two(One):
    def display(self):
        print("second class")
        super().display()
obj=Two()
obj.display()# here i want first first class i will use super keyword


# key word Argumens and args
def add(*args):
    print(args)
add(10,20)
def add(*args):
    return sum(args)
print(add(10,20))
print(add(10,20,30))

class Employee:
    def work(self):
        print("Employee working")


class Developer(Employee):
    def work(self):
        print("Developer coding")
        super().work()

obj = Developer()
obj.work()
'''
#Encapsulation...
'''
class Good:
    x=100
    def fun(self):
        print(self.x)
        print("bhharath")
obj=Good()
obj.fun()
print(obj.x)

class Employee:
    def __init__(self, name, salary,age):
        self.name = name
        self.__salary = salary
        self.__age=age

    def display_salary(self):
        print("Salary:", self.__salary)

employee1 = Employee("Bharath", 50000,23)
print("name",employee1.name)
print(employee1._Employee__age)
employee1.display_salary()

class Employee:

    def __init__(self, employee_id, name, age, salary):
        self.employee_id = employee_id
        self.name = name
        self.age = age
        self.__salary = salary

    def display(self):
        print("Employee ID :", self.employee_id)
        print("Name        :", self.name)
        print("Age         :", self.age)
        print("Salary      :", self.__salary)


employee1 = Employee(101, "Bharath", 23, 50000)

employee1.display()

# Trying to modify private salary from outside
employee1.__salary = 100000

employee1.display()

# using the super keyword...
class Employee:

    def work(self):
        print("Employee is working")


class Developer(Employee):

    def work(self):
        print("Developer is coding")
        super().work()

obj=Developer()
obj.work()

#absraction 
from abc import ABC, abstractmethod

class Employee(ABC):

    @abstractmethod
    def work(self):
        pass


class Developer(Employee):

    def work(self):
        print("Developer is coding")


obj1 = Developer()
obj1.work()

# Employee management system...
class Employee:
    def __init__(self,employee_id,name,salary):
        self.employee_id=employee_id
        self.name=name
        self.salary=salary
    def display(self):
        print("employee id :",self.employee_id)
        print("name :",self.name)
        print("salary :",self.salary)
class Developer(Employee):
    def work(self):
        print("Developer is coding")
obj=Developer(101,"bharath",50000)
obj.display()
obj.work()


class Employee:
    def __init__(self,employee_id,name,salary):
        self.employee_id=employee_id
        self.name=name
        self.salary=salary
    def display(self):
        print("employee id :",self.employee_id)
        print("name :",self.name)
        print("salary :",self.salary)
class Developer(Employee):
    def work(self):
        print("Developer is coding")
        super().display()
obj=Developer(101,"bharath",50000)
#obj.display()
obj.work()
'''