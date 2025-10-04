# info={
#     "name":"ayush raj",
#     "age":21,
#     "college":"MIT AOE",
#     "location":"patna",
# }
# for key in info:
#     print(f"The value corresponding to the key {key} is {info[key]}")
# print(list(info.keys()))
# print(len(info))
# print(info.values())
# print(list(info.items()))

# pair=list(info.items())
# print(pair[0])

# print(info.get("college"))
# print(info["name"])

# newinfo={
#     "location":"pune",
#     "company":"microsoft"
# }

# info.update(newinfo)
# print(info)

# print(info)
#info["location"]="pune"
#info["is adult"]=True
# print(info)
# print(type(info))

# null={}
# print(null)
# null["device"]="laptop"
# print(null)

# dict={
#     "table":["a piece of furniture","lists of facts and figure"],
#     "cat":"a small animal"
# }

# dict={}
# x=int(input("enter the marks of physics:"))
# y=int(input("enter the marks of chemistry:"))
# z=int(input("enter the marks of mmathematics:"))

# newdict={
#     "physics":x,
#     "chemistry":y,
#     "mathematics":z,

# }
# print(newdict)
# dict.update(newdict)
# print(dict)

students={
    "yash":99.9,
    "ayush":96.45,
    "sameer":90.45,
    "saqlain":99.99
}
max_percentage=max(students.values())
print(f"The CR of the class with the maximum percentage of",max_percentage)




