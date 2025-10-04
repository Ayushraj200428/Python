# i=0
# while(i<100):
#    if(i==18):
#       break
#    print(i)
#    i=i+1

# i=0
# while(i<=100):
#     if(i%2!=0):
#         i=i+1
#         continue
#     print(i)
#     i=i+1

n=int(input("Enter the no."))
i=2
bool=False
while(i<=n-1):
    if(n%i==0):
        bool=True
        break
    i=i+1
if(bool==True):
    print("The no. is composite no.")
else:
    print("The no. is prime no.")