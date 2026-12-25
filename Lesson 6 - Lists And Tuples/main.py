# empty_list = []

# print(empty_list)
# print(type(empty_list))

# empty_list = list()
#
# print(empty_list)

# lst = [1, 2, 3, 4, 5]
#
# print(len(lst))

# names = ["otar", "alex", "nino", "giorgi", "luka", "ivan", "sandro", "nika", "ana", "mari"]
#
# print(len(names))

# name = "otar"
#
# lst = list(name)
#
# print(lst)

# nums = list(range(1, 11))
#
# print(nums)

# mixed_list = [1, "otar", 3.14, True , False, None, [1, 2, 3], 8]

# print(len(mixed_list))

# print(mixed_list[0])
# print(mixed_list[6])
# print(mixed_list[7])
# print(mixed_list[-1])
# print(mixed_list[-4])

# print(mixed_list[1:4])
# print(mixed_list[1:6:2])

# print(mixed_list[-2][1])
# print(mixed_list[1][1])

# mixed_list = [1, "otar", 3.14, True , False, None, [1, 2, 3], 8, "test"]

# mixed_list[1] = "alex"
#
# print(mixed_list)

# for elem in mixed_list:
#     print(elem)
#
# for i in range(len(mixed_list)):
#     print(f"index: {i}, value: {mixed_list[i]}")

# mixed_list = [1, "otar", 3.14, True , False, None, [1, 2, 3], 8, "test"]

# mixed_list.append("new element")
# mixed_list.pop(1)
# popped = mixed_list.pop()
#
# print(popped)
# removed = mixed_list.remove("test")
#
# print(removed)
# mixed_list.remove(True)

# mixed_list.insert(1, "inserted element")

# print(mixed_list)

# mixed_list = [1, "otar", 3.14, True , False, None, [1, 2, 3], 8, "test"]

# mixed_list.clear()
# print(mixed_list.count(1))
# mixed_list.reverse()
# mixed_list.sort()

# num_list = [7, 4, 8, 9, 1]
# num_list.sort(reverse=True)


# print(num_list)

# names = ["otar", "alex", "nino", "giorgi", "luka", "ivan", "sandro", "nika", "ana", "mari"]
#
# names.sort(reverse=True)
#
# print(names)

# mixed_list = [1, "otar", 3.14, True , False, None, [1, 2, 3], 8, "test"]

# mixed_list.extend([[1, 2], 6])
# print(mixed_list.index(8))

# print(mixed_list)

# lst1 = [1, 2]
# lst2 = lst1.copy()
# lst3 = lst1
#
# lst1.append(3)
#
# print(lst1)
# print(lst2)
# print(lst3)

# print(id(lst1))
# print(id(lst2))
# print(id(lst3))

# print(lst1 is lst2)
# print(lst1 is lst3)

# print(lst1 == lst2)
# print(lst1 == lst3)

# a = [1, 2]
# b = [3, 4]

# lst1 = [[1, 2], [3, 4]]
# lst2 = lst1.copy()
#
# lst1[0] = [1, 2, 5]
#
# print(lst1)
# print(lst2)

# from copy import deepcopy
#
# lst1 = [[1, 2], [3, 4]]
# lst2 = deepcopy(lst1)
#
# lst1[0].append(5)
#
# print(lst1)
# print(lst2)


# lst = []
#
# for i in range(1, 11):
#     lst.append(i)
#
# print(lst)


# lst = [i for i in range(1, 11)]
#
# print(lst)


# names = ["otar", "alex", "nino", "giorgi", "luka", "ivan", "sandro", "nika", "ana", "mari"]
#
# new_names = [name.capitalize() for name in names]
#
# print(new_names)

# names = ["otar", "alex", "nino", "giorgi", "luka", "ivan", "sandro", "nika", "ana", "maria"]
#
# new_names = [name.capitalize() for name in names if len(name) > 4]
#
# print(new_names)

# my_tuple = (1, 2, 3, 4, 5)

# print(type(my_tuple))

# print(len(my_tuple))
# print(my_tuple[0])

# my_tuple = ("otar", )
#
# print(type(my_tuple))

# mixed_tuple = (1, "otar", 3.14, True , False, None, [1, 2, 3], 8, "test")

# mixed_tuple = mixed_tuple + (9, 10)

# mixed_tuple[6][1] = 4

# print(mixed_tuple)

# for elem in mixed_tuple:
#     print(elem)

# lst = list(mixed_tuple)
# lst.append(9)
#
# mixed_tuple = tuple(lst)
#
# print(mixed_tuple)









