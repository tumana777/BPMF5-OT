# a, b, *c = 1, 2, 3, 4
#
# print(a)
# print(b)
# print(c)

# a, b, *c = 1, 2, 8
#
# print(a)
# print(b)
# print(c)

# a, *b, c = 1, 2, 8, 9
#
# print(a)
# print(b)
# print(c)

# a = 1, 2
#
# print(a)

# names_list = ["otar", "alex", "nino", "giorgi", "luka"]
#
# ages_list = [45, 26, 35, 28, 64]
#
# for i in range(len(names_list)):
#     print(f"{names_list[i]} is {ages_list[i]} years old")

# empty_dict = {}

# empty_dict = dict()
#
# print(empty_dict)
# print(type(empty_dict))

# student = {"name": "otar", "age": 35}
#
# print(student)
# print(len(student))

# persons = {
#     "otar": 35,
#     "alex": 26,
#     "nino": 35,
#     "giorgi": 28,
#     "luka": 64
# }

# print(len(persons))

# print(persons)

# my_dict = {
#     "str": "string",
#     "int": 1,
#     "float": 1.1,
#     "bool": True,
#     "list": [1, 2, 3],
#     "tuple": (1, 2, 3),
#     "dict": {"key": "value"},
#     "none": None,
# }
#
# print(my_dict)

# my_dict = dict(name="alex", age=26, gender="male")

# my_dict = {
#     "str": "string",
#     1: "int",
#     1.1: "float",
#     None: "none",
#     True: "bool",
#     (1, 2): "tuple"
# }

# print(len(my_dict))
# print(my_dict)


# persons = {
#     "otar": 35,
#     "alex": 26,
#     "nino": 35,
#     "giorgi": 28,
#     "luka": 64
# }

# print(persons["alex"])
# print(persons["nino"])
# print(persons["luka"])

# print(persons["Otar"])

# persons["alex"] = 27
# persons["ana"] = 54

# del persons["nino"]
#
# print(persons)

# persons = {
#     "otar": 35,
#     "alex": 26,
#     "nino": 35,
#     "giorgi": 28,
#     "luka": 64
# }

# for i in persons:
#     print(i)

# for i in persons:
#     print(f"{i} is {persons[i]} years old")


# students = {
#     "student1": {
#             "name": "alex",
#             "age": 26,
#             },
#     "student2": {
#             "name": "nino",
#             "age": 35,
#             },
#     "student3": {
#             "name": "luka",
#             "age": 28,
#             }
# }
#
# print(students["student1"]["name"])


# persons = {
#     "otar": 35,
#     "alex": 26,
#     "nino": 35,
#     "giorgi": 28,
#     "luka": 64
# }

# print(persons.get("Alex", "No such name"))
# persons.clear()
# popped = persons.pop("alex")
# popped = persons.popitem()
# print(popped)

# persons.update({"alex": 27, "ana": 54})
# persons.setdefault("alex", 54)
# print(persons)

#
# persons = {
#     "otar": 35,
#     "alex": 26,
#     "nino": 35,
#     "giorgi": 28,
#     "luka": 64
# }

# print(list(persons.keys()))
# print(list(persons.values()))

# print(list(persons.items()))

# for key, value in persons.items():
#     print(f"key: {key}, value: {value}")


# names = ["alex", "nino", "giorgi", "luka", "ivan"]
# ages = [26, 35, 28, 64, 99]
#
# my_dict = dict.fromkeys(names, ages)
#
# print(my_dict)

# my_dict = {i: i * i for i in range(1, 11)}
#
# print(my_dict)

# my_dict = {"name": i for i in range(1, 11)}
#
# print(my_dict)


# my_set = {10, 7, 8, 6, 7, 8, 9}

# print(type(my_set))
# print(len(my_set))
# print(my_set)
# print(6 in my_set)

# my_set = set()

# print(type(my_set))

# names_set = {"alex", "nino", "giorgi", "luka", "ivan"}
#
# for name in names_set:
#     print(name)

# int_set = {100, 4, 25, -230, 250}
#
# print(int_set)

# mixed_set = {1, "otar", 3.14, True , False, None, (1, 2), 8, "test"}
#
# print(mixed_set)


# names_set = {"alex", "nino", "giorgi", "luka", "ivan"}

# names_set.remove("alex")
# names_set.pop()

# popped = names_set.pop()
# print(popped)


# names_set.add("ana")
# print(names_set)

# set1 = {1, 2, 3, 4, 5}
# set2 = {2, 3, 4, 5, 6}
#
# print(set1.symmetric_difference(set2))

# names_list = ["alex", "nino", "giorgi", "luka", "ivan", "alex", "nino", "giorgi", "luka", "ivan"]

# names_set = set(names_list)
#
# new_list = list(names_set)
#
# print(new_list)

set1 = {i * 2 for i in range(1, 11)}

print(set1)










