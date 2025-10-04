x=int(input("Enter the 1st no.:"))
y=int(input("Enter the 2nd no.:"))
z=int(input("Enter the 3rd no.:"))
if(x>y):
    if(x>z):
        print("The greatest among 3 is",x)
    else:
        print("The greatest among 3 is",z)
else:
    if(y>z):
        print("The greatest among 3 is",y)
    else:
        print("The greatest among 3 is",z)