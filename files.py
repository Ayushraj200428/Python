# f=open("docu.txt","r")
# data=f.read()# we can pass any no. in this parathisis, 
# so that read function can read up to that no.
# print(data)
# print(type(data))
# f.close()


# f=open("docu.txt","r")
# line1=f.readline()
# print(line1)
# line2=f.readline()
# print(line2)
# data=f.read()
# print(data)
# f.close()


# f=open("docu.txt","w")
# f.write("I am learning javascript")
# f.close()


# f=open("docu.txt","a")
# f.write("\nafter that I will start backend")
# f.close()



# f=open("docu.txt","a+")
# f.write(" Hello World!!")
# f.close()

# f=open("ayush.txt","w+")
# f.write("ayush raj mishra")
# f.close()

# f=open("ayush.txt","r+")
# f.write("buchu")
# f.close()


# f=open("ayush.txt","r")
# data=f.read()
# print(data.count("raj"))
# f.close()


f=open("docu.txt")
count=0
for i in f:
    x=i.split()
    count=count+len(x)
print(count)


f=open("samlpe.txt","w")
f.write("hello my name is  ayush rah  vbrg  aidjcfhhr howsbegf vughdb f ")
f.close()


f=open("samlpe.txt")
x=open("asdfd.txt","w")
for i in f:
    x.write(i)
x.close()
f.close()







