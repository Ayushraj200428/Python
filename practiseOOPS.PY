# class Friends:
#     area="patna"
#     def __init__(self,name,marks,family) -> None:
#         self.name=name
#         self.marks=marks
#         self.family=family
#         print("adding new object")
#     def ayush(self):
#         print("ayush raj is a great boy",self.family,self.name)
# f1=Friends("ayush",97,"mishra")
# print(f1.name)
# print(f1.marks)
# print(f1.family)
# f1.ayush()





# class Student:
#     def __init__(self,name,marks) -> None:
#         self.name=name
#         self.marks=marks
#     def average(self):
#         sum=0
#         for i in self.marks:
#             sum=sum+i
#         return sum/len(self.marks)
# s1=Student("Tony stark",[99,88,91])
# print("The average marks of",s1.name ,"in its respective 3 subject is:",s1.average())
# print(s1.name)
# s1.name="ironman"
# print(s1.name)




# class Account:
#     def __init__(self,balance) -> None:
#         self.balance=balance
#     def debit(self,amount):
#        self.balance=self.balance-amount
#        print("Rs",amount,"was debited")
#        print("Total balance is:",self.bal())
#     def crebit(self,amount):
#        self.balance=self.balance+amount
#        print("Rs",amount,"was crebited")
#        print("Total balance is:",self.bal())
#     def bal(self):
#         return self.balance
# acc1=Account(10000)
# print(acc1.balance)
# print(acc1.account)
# acc1.debit(5000)
# acc1.crebit(20000)




# class circle:
#     def __init__(self,radius) -> None:
#         self.radius=radius
#     def area(self):
#         return 3.14*self.radius*self.radius
#     def perimeter(self):
#         return 2*3.14*self.radius
# ayush=circle(3)
# print("The area of the circle whose radius is 3-",ayush.area())
# print("The perimeter of the circle whose radius is 3-",ayush.perimeter())

        




# class Employee:
#     def __init__(self, role, department, salary) -> None:
#         self.role = role
#         self.department = department
#         self.salary = salary
# class engineer(Employee):
#     def __init__(self,name,age,role, department, salary) -> None:
#        self.name=name
#        self.age=age
#        super().__init__(role, department, salary)
#     def show(self):
#         print(self.name,self.age,self.role, self.department, self.salary)

# e1=engineer("ayush raj",21,"SDE-1","GOOGLE SEARCH",150000)
# e1.show()




# class complex:
#     def __init__(self,real,img) -> None:
#        self.real=real
#        self.img=img
#     def show(self):
#         print(self.real,"+",self.img,"i")
#     def __add__(self,num2):
#         newreal=self.real+num2.real
#         newimg=self.img+num2.img
#         return complex( newreal,newimg)
#     def __sub__(self,num2):
#         newreal=self.real-num2.real
#         newimg=self.img-num2.img
#         return complex( newreal,newimg)
# num1=complex(3,6) 
# num1.show()
# num2=complex(4,3) 
# num2.show()
# num3=num1+num2
# num3.show()
# num4=num1-num2
# num4.show()




# import random
# import string
# values=string.ascii_letters+string.digits+string.punctuation
# pass_length=12
# password=""
# for i in range(pass_length):
#     password=random.choices(values)+password
# print("Your password is:",password)




# import random
# comp=random.randint(1,100)
# while True:
#     x=int(input("Guess the no.:"))
#     if(comp==x):
#         print("congratulation! you have guess the correct no.")
#         break
#     elif(comp>x):
#         print("Try Again! guess bigger no.")
#     else:
#         print("Try Again! guess smaller no.")
