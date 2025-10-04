# x=int(input("enter the no.:"))
# n=x
# reverse=0
# while(n!=0):
#     lastdigit=n%10
#     reverse=reverse*10+lastdigit
#     n//10
# if(x==reverse):
#     print("The given no. is palindrone")
# else:
#      print("The given no. is not palindrone")



# x=int(input("enter the no.:"))
# list=[12,31,25,78,36,92,80,26,48,1]
# i=0 
# bool=False
# while i<len(list):
#     if(x==list[i]):
#         bool=True
#     i=i+1
# if(bool==True):
#     print("The given no. is present is the list")
# else:
#     print("The given no. is not present is the list") 


# n=int(input("Enter the no.:"))
# i=1
# product=1
# while(i<=n):
#     product=product*i
#     i=i+1
# print(product)


n=int(input("Enter the no.:"))
i=1
sum=0
while(i<=n):
    if(i%2!=0):
        sum=sum+i
        print(i)
        i=i+1
    else:
        i=i+1
print("The sum of all even nos. from 1 to",n,"is:",sum)

# y=int(input("Enter the no.:"))
# i=y
# while(i>=0):
#     print(i)
#     i=i-1

# n=int(input("Enter the no.:"))
# for i in range(1,11):
#     print(n*i)

# gameno=28
# userno=int(input("Enter the gameno:"))
# if(gameno!=userno):
#     print("sorry,try again!!")
# else:
#     print("you have successfully guess the gameno")


# n=int(input("Enter the no.:"))
# sum=0
# while(n!=0):
#     lastdigit=n%10
#     square=lastdigit*lastdigit
#     sum=sum+square
#     n=n//10
# print("The sum of square of the digits of the no.is:",sum)

# n=int(input("Enter the no.:"))
# i=n
# while(i>=1):
#     square=i*i
#     cube=i*i*i
#     print("The square of the no." ,i,"is:",square,"\nThe cube of the no." ,i,"is:",cube,"\n")
#     i=i-1



