x=int(input("Enter the value of x:"))
if((x%5==0 or x%3==0) and x%15!=0):
    print("The no. is divisible by 5 or 3 but not divisible by 15")
elif((x%5==0 or x%3==0) and x%15==0):
    print("The no. is divisible by 5 or 3 and divisible by 15")
else:
    print("The no. is not divisible by 5 or 3 nor by 15")
    