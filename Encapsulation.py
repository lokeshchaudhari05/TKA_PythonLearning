"""
Encapsulation :
    Encapsulation is object-oriented programming concept.
    Encapsulation refers to the binding of data and methods in the class.
    It also helps control how data is accessed and modified.
    wrapping/binding data(variables + methods) into an single unit(class).
    data get binded and hided also(i.e. only displaying required data and hiding important data).
    example : medicine capsule

    Advantages :
        secured 
        easy to access
        data does not get loss

Access modifier / Specifiers :
Naming Conventions :

Public ---> Access Anywhere
Protected ---> (_) starts with Single Underscore --> _a --> Inside class & subclasses
Private ---> (__) Starts with double underscore --> __a --> no one can access it directly(name mangling)

How we can achieve Encapsulation :
1. firstly make variable as private(using __)
2. Generate its public getter & setter
   getter --> It is used to get/retrieve data
   setter --> It is used to update the data 


Annotations :
@property ---> obj.getbalance can be work also as obj.balance  
"""
# Without Encapsulation

# class Student:

#     def __init__(self, name, age):
#         self.name = name
#         self.__age = age  

# std = Student("Lokesh", 20)

# print("Name:", std.name)
# print("Age:", std.__age )




# Using Capsulation

# class Bank():
#     def __init__(self, balance):
#         self.__balance = balance

#     @property
#     def getbalance(self):
#         return self.__balance

#     @getbalance.setter
#     def set__balance(self, amount):
#         if amount > 0:
#             self.__balance += amount
#         else:
#             print("Invalid Amount")

     
# b = Bank(2200)
# print(b.get__balance())
# b.set__balance(1800)
# print(b.b.get__balance())

# print(b.getbalance()) ---> Using annotations
# b.set__balance(1800)
# print(b.b.getbalance())




# class Demo():
#     def __init__(self, a):
#         self.__a = 
# d = Demo(24)
# # print(d.__a)
# print(d._Demo__a) ---> Name mangling
        



# class Student():

#     def __init__(self, name, age):
#         self.__name = name
#         self.__age = age

#     def getdetails(self):
#         return self.__name,  self.__age

# std = Student("Rohan", 21)
# # print(std.getdetails())
# name, age = std.getdetails()

# print("Name :", name)
# print("Age :", age)




# class BankAccount:
#     def __init__(self, balance):
#         self.__balance = balance

#     def deposit(self, amount):
#         if amount >= 0:
#             self.__balance += amount
#             print("Deposited Amount:", amount)
#             print("Updated Balance:", self.__balance)
#         else:
#             print("Enter valid amount")

#     def show_balance(self):
#         print("Available Balance:", self.__balance)

#     def get_balance(self):
#         return self.__balance


# b = BankAccount(12000)
# b.deposit(5000)
# balance = b.get_balance()
# b.show_balance()


    

# class Employee:
#     def __init__(self, salary):
#         self.__salary = salary

#     def getsalary(self):
#         return self.__salary

#     def setsalary(self, salary):
#         self.__salary = salary


# e = Employee(45000)
# e.setsalary(60000)
# salary = e.getsalary()
# print(salary)  




# class Mobile:

#     def __init__(self, price=0):
#         self.__price = price

#     def setprice(self, price):
#         self.__price = price

#     def getprice(self):
#         return self.__price

# m = Mobile()
# m.setprice(29000)
# price = m.getprice()
# print(price)




class ATM:

    def __init__(self, balance):
        self.__balance = balance

    def withdrawl(self, amount):
        if amount <= 0 and amount >= self.__balance:
            print("Enter Valid Amount")
        else:
            self.__balance -= amount
            print("Withdrawl Amount: ",amount)
            print("Updated Balance: ",self.__balance)
    
    def getbalance(self):
        return self.__balance

a = ATM(11111)
a.withdrawl(5000)
balance = a.getbalance()
print(balance)        