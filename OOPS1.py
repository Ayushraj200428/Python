class Student:
    name="ayush"
s1=Student()
print(s1)   

class Car:
    color="red"
    model="BMW"
c1=Car()
print(c1.color)
print(c1.model)

# object is also known as instance

# constructor or init function is always create at the time of creation of object

class Student:
    def __init__(self) -> None:
        print("Adding new object")
    name="ayush"
s1=Student()
print(s1)


class Student:
    college_name="MIT AOE"
    def __init__(self,name,marks) -> None:
        self.name=name
        self.marks=marks
        print("Adding new object")
    def welcome(self):
        print("welcome students",self.name,self.marks)
    @staticmethod
    def hello():
        print("hello world ")
s1=Student("omji",89)
print(s1.name)
print(s1.marks)
print(s1.college_name)
s2=Student("ayush",98)
print(s2.name)
print(s2.marks)
print(s2.college_name)
s2.welcome()
s2.hello()
print(s1.name)
del s1.name
print(s1.name)
print(s1)
del s1
print(s1)

# Wrapping data and function into a single unit(object),this is called encapsulation.

# Hiding the implementation details of a class and only showing the essential features to the user, this is called abstraction.

class Acccount:
    def __init__(self,balance,account_no) -> None:
        self.balance=balance
        self.account_no=account_no
    def debit(self,amount):
        self.balance=self.balance-amount
        print("Rs",amount,"is debited")
        print("Total balance is",self.bal())
    def credit(self,amount):
        self.balance=self.balance+amount
        print("Rs",amount,"is credited")
        print("Total balance is",self.bal())
    def bal(self):
        return self.balance
        
        


a1=Acccount(20000,45980005062636)
a1.debit(280)
a1.credit(3000)


















