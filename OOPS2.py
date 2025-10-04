# class Person:
#     __name="ayush raj"
#     print(__name)
#     def __hello(self):
#         print("hello world")
#     def welcome(self):
#         self.__hello()
# a1=Person()
# a1.welcome()




# class Car:
#     color="black"
#     @staticmethod
#     def start():
#         print("car start")
#     @staticmethod
#     def stop():
#         print("car stop")
# class Toyotacar(Car):
#     def __init__(self,name) -> None:
#         self.name=name
# c1=Toyotacar("fortuner")
# c2=Toyotacar("prius")
# print(c1.name)
# print(c1.color)
# class area(Toyotacar):
#     def __init__(self,area) -> None:
#         self.area=area
# ar1=area("patna")       
# ar1.start()
# print(ar1.color)
# print(Car.color)




# class A:
#     def welcome(self):
#         print("welcome to class A")
# class B:
#     def hello(self):
#         print("hello world")
# class C(A,B):
#     def python(self):
#         print("learning OOPS")
# ayush=C()
# ayush.welcome()
# ayush.python()
# ayush.hello()   




# class Car:
#     def __init__(self,type) -> None:
#         self.type=type
#     @staticmethod
#     def start():
#         print("car start")
#     @staticmethod
#     def stop():
#         print("car stop")

# class Toyotacar(Car):
#     def __init__(self,name,type) -> None:
#         self.name=name
#         super().__init__(type)

# car1=Toyotacar("fortuner","electric")
# print(car1.type)




# class Student:
#     name="harshit"
#     @classmethod
#     def replace(cls,name):
#         cls.name=name
# s1=Student()
# print(s1.name)
# s1.replace("ayush")
# print(s1.name)




# class student:
#     def __init__(self,name,marks) -> None:
#        self.name=name
#        self.marks=marks
#     def average(self):
#         sum=0
#         for i in self.marks:
#             sum=sum+i
#         return sum/len(self.marks)
# s1=student("ayush raj",[98,96,94])
# print("The average marks of",s1.name,"is:",s1.average())
# print(s1.name)
# s1.name="omji"
# print(s1.name)




# class student:
#     def __init__(self,phy,chem,maths) -> None:
#         self.phy=phy
#         self.chem=chem
#         self.maths=maths
#     def percentage(self):
#         return (self.phy+self.chem+self.maths)/3
# s1=student(93,84,97)
# s1.maths=80
# print(s1.percentage())




# class account:
#     def __init__(self,balance) -> None:
#         self.balance=balance
#     def debit(self,amount):
#         self.amount=amount
#         self.balance=self.balance-amount
#         print("Rs",self.amount,"was debited from your account")
#         print("The total balance is:",self.getbalance())
#     def credit(self,amount):
#         self.amount=amount
#         self.balance=self.balance+amount
#         print("Rs",self.amount,"was credited in your account")
#         print("The total balance is:",self.getbalance())
#     def getbalance(self):
#         return self.balance
# acc1=account(50000)
# acc1.debit(40000)
# acc1.credit(90000)




# class complex:
#     def __init__(self,real,img) -> None:
#         self.real=real
#         self.img=img
#     def show(self):
#         print(self.real,"+ i",self.img)
#     def __add__(self,num2):
#         newreal=self.real+num2.real
#         newimg=self.img+num2.img
#         return complex( newreal, newimg)
#     def __sub__(self,num2):
#         newreal=self.real-num2.real
#         newimg=self.img-num2.img
#         return complex( newreal, newimg)

# num1=complex(3,6)
# num1.show()
# num2=complex(2,5)
# num2.show()
# num3=num1+num2
# num3.show()
# num4=num1-num2
# num4.show()


        