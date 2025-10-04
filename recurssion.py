def show(n):
    if(n==-1):
        return
    show(n-1)
    print(n)
    
show(9)

def fact(n):
    if(n==1 or n==0):
        return 1
    return n*fact(n-1)
n=int(input("Enter the no.:"))
product=fact(n)
print("The factorial of",n, "is ",product)

def addition(n):
   if(n==1):
      return 1
   return n+addition(n-1)
n=int(input("enter the no.:"))
ayush =addition(n)
print("The sum of first",n,"natural no. is",ayush)


def power(x,n):
    if(x==1 or n==0):
        return 1
    return x**n
    
    
x=int(input("Enter the base value:"))
n=int(input("Enter the power:"))
exponent=power(x,n)
print("The value for",x,"raise to the power",n,"is:",exponent)



  

# y=int(input("Enter the no.:"))
# sum=0
# while(y!=0):
#     lastdigit=y%10
#     sum=sum+lastdigit
#     y//10
# print(sum)

