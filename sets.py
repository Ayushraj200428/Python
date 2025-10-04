#set1={1,2,3,4,5,6,7}
# print(set1)
# print(type(set1))
# print(len(set1))

# set1.add(9)
# print(set1)
# set1.add((1,5,7,3))
# print(set1)


# set1.remove(9)
# print(set1)

#set1.pop()
#print(set1)

# set1.clear()
# print(set1)

# null=set()

# set2={65,34,1,3,8,9,0}
# set3={12,34,0,1,4,7,9}

# print(set2.union(set3))
# print(set2.intersection(set3))

# subject={"java","c++","python","javascript","c"}
# print(len(subject))

# set4={(9,),9.0}
# print(set4)

age={23,67,90,45,12,17,18,20}
sum=0
for i in age:
    sum=sum+i
print(f"The average age of the given set is:",{sum/len(age)})


temp={27,12,37,42,40,21,4}
min_temp=min(temp)
max_temp=max(temp)
avg_temp=sum(temp)/len(temp)

print(f"min temperature:{min_temp}")
print(f"max temperature:{max_temp}")
print(f"avg temperature:{avg_temp}")