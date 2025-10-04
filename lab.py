import math
n=int(input("Enter the no.:"))
x=n
count=0
while(n>0):
    n=n//10
    count =count+1
if(count==1):
    print("square of a no. is:",x*x)
elif(count==2):
    print("The square root of the no. is",math.sqrt(x))
else:
    print("The cube root of the no. is",math.cbrt(x))