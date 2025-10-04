n=int(input("Enter the no.:"))
reverse=0
while (n!=0):
    lastdigit=n%10
    reverse=reverse*10+lastdigit
    n=n//10

print("The reverse of the given no. is",reverse)

         