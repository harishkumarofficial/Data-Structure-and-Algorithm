# this_dict = dict(name="Harish", age=2)
# print(this_dict)

from multiprocessing.dummy import dict

# car = {
#     "name":"Harish",
#     "age":19
# }

# print(car.keys())

# car["married"] = "No"

# print(car.keys())
# print(car.values())

# thisdict = {
#     "brand": "Ford",
#     "model": "Mustang",
#     "year": 1964
# }

# if "modecl" in thisdict:
#     print("Yes, 'model' is one of the keys in the thisdict dictionary")

# else:
#     print("Does not exists")

# thisdict = {
#     "brand": "Ford",
#     "model": "Mustang",
#     "year": 1964
# }

# thisdict.add(
#     {"f_name":"Arumugam",
#     "f_name": "Arumugam"}
# )
# print("this_list:", thisdict[0])


thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
mydict = dict(thisdict)
print(mydict)
