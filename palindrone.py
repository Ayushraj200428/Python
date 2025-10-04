n=int(input("Enter the no.:"))
x=n
reverse=0
while (n!=0):
    lastdigit=n%10
    reverse=reverse*10+lastdigit
    n=n//10

if(reverse==x):
    print("The given no. is palindrone no.")
else:
     print("The given no. is not palindrone no.")


         