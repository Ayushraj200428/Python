x=int(input("Enter the marks of maths:"))
y=int(input("Enter the marks of science:"))
if(x>=80 & y>=80):
    print("Grade of the students is A+")
elif(x<80 & y>=80):
     print("Grade of the students is A")
elif(x<80 & y<80):
     print("Grade of the students is B+")
elif(x>=80 and y<80):
     print("Grade of the students is B")