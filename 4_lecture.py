# print("======= Dictionary Functions ==========")
# student = {
#     "name": "Ahmed Raza",
#     "class": 10,
#     "subjects": [
#         "math","english","urdu"
#     ],
#     "age": "19"
# }
# student["age"] = 20
# print(list(student.keys()))                 # get all keys
# print(list(student.values()))               # get all values
# print(list(student.items()))                # get all key value pairs
# print(student["age"])                       # get the key value (if we use this and enters the wrong name of key we got the error)
# print(student.get("name1"))                 # get the key value (if we use this and enters the wrong name of key we didnt get any error because the get returns none if the key is                                              not found )
# student.update({"city":"karachi"})          # if we want to add new key value pairs we use update method
# print(student)                              
# print("======= Dictionary Functions ==========")
# print("======= Sets Functions ==========")
student_names_new = {"ahmed","raza","minhal"}
student_names = {"fahad","ayesha","raza","ahmed"}
student_names.add("ehtisham")
# student_names.remove("ayesha")
# student_names.pop()
# student_names.clear()
print(student_names)
print(student_names.union(student_names_new))
print(student_names.intersection(student_names_new))
# print("======= Sets Functions ==========")