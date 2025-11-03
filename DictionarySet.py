# b=25

# info1 = {
#     "key" : "value",
#     "name" : "bibek",
#     "surname" : "Shrestha",
#     "age" : b,
#     "is_adult" : b > 18, 
# }
# print(info1["key"])
# print(type(info1["key"]))
# print(info1["age"])
# print(info1)


#Nested dictionary
# student = {
#     "name" : "Bibek",
#    "subjects" : {
#         "physics" : 76,
#         "Maths" : 92,
#         "Chemistry" : 84
#     }
# }
# print(student["subjects"]["physics"]) #to print value in nested dictionary
# print(list(student["subjects"].keys())) #to print all the keys of a dictionary
# print(list(student.items())) # returns all (key,value) pairs as a tuple
# print(student.get("name"))
# print(student["name"])

# newDict = {
#     "name" : "abishek",
#     "class" : "ten"
# }
# student.update(newDict)
# print(student)


# SETS
collection = {1,"nuave", 2, 3, 5, 1, 8, "Nepal"}
print(collection)
print(collection)
collection1 = set()
collection1.add(2)
collection1.add(3)
collection1.add("nuave")
collection1.remove(3)
print(collection1)
print(collection.union(collection1))
print(collection.intersection(collection1))