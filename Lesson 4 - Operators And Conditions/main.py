# a = 8

# a = a + 1
# a += 1

# a = a - 1
# a -= 1
#
# a = a * 2
# a *= 2
#
# a = a / 2
# a /= 2
#
# a = a ** 2
# a **= 2
#
# a = a % 2
# a %= 2
#
# a = a // 2
# a //= 2
#
#
#
# print(a)

# print(True and False)
# print(True and True)
# print(False and False)
# print(False and True)

# print(True or False)
# print(True or True)
# print(False or False)
# print(False or True)

# print(not True and False)
# print(not True and True)
# print(not False and False)
# print(not False and True)


# print(not (True and False))
# print(not (True and True))
# print(not (False and False))
# print(not (False and True))


# print(True and False and True and False and True)
# print(True or False or True or False or True)

# print(True or False and True and False or True and False)

# print(-7 and 8 and 9 and 0.0 and 12 and None)
# print(-7 or 8 or 9 or 0.0 or 12 or None)

# print(" " or 5 or 3.14 or None or False)
# print(" " and 5 and 3.14 and None and False)

# a = 7
# b = 4

# print(a > b)
# print(a < b)
# print(a >= b)
# print(a <= b)
# print(a == b)
# print(a != b)

# print(a == b or a < b)

# print('o' > 'b')
# print('a' > 'A')

# print(10 < 15 > 12 < 4)

# a = 6
# b = 6

# a = []
# b = []

# print(id(a))
# print(id(b))
#
# print(a == b)
# print(a is b)


# a = int("100")
# b = int("100")
#
# print(id(a))
# print(id(b))
#
# print(a == b)
# print(a is b)

# a = 8
# b = 9
#
# if a > b:
#     print("a is less than b")
#     print("hello world")
#     print("end of Block")
# else:
#     print("This is printed because not true")


# name = input("Enter your name: ").title()
#
# if name == "Otar":
#     print("Hello Otar")
# elif name == "Alex":
#     print("Hello Alex")
# elif name == "Nika":
#     print("Hello Nika")
# else:
#     print("Hello stranger")

# name1 = input("Enter your name1: ").title()
# name2 = input("Enter your name2: ").title()
#
# if name1 == "Otar":
#     print("Hello Otar")
# if name2 == "Alex":
#     print("Hello Alex")
# elif name2 == "Nika":
#     print("Hello Nika")
# else:
#     print("Hello stranger")


# username = "admin"
# password = "admin123"
#
# user_username = input("Enter your username: ")
# user_password = input("Enter your password: ")
#
# if (user_username == username
#     and user_password == password
#     ):
#     print("You are logged in")
# else:
#     print("Invalid username or password")


# name = input("Enter your name: ").title()

# if name == "Otar": print("Hello Otar"); print("Welcome to the system"); print("Have a nice day")
# else: print("Hello stranger") ; print("Welcome to the system"); print("Have a nice day")

# print("Hello Otar") if name == "Otar" else print("Hello stranger") # Ternary Operator


# username = "admin"
# password = "admin123"
# phone_number = 5555
#
# user_username = input("Enter your username: ")
#
# if user_username == username:
#     user_password = input("Enter your password: ")
#
#     if user_password == password:
#         user_phone_number = int(input("Enter your phone number: "))
#
#         if user_phone_number == phone_number:
#             print("You are logged in!")
#         else:
#             print("Invalid phone number")
#     else:
#         print("Invalid password")
# else:
#     print("Invalid username")

# print("Program Started")
#
# try:
#     number1 = int(input("Enter a number1: "))
#     number2 = int(input("Enter a number2: "))
#
#     print(number1 / number2)
# except ValueError:
#     print("Invalid input. Please enter a valid number.")
# except ZeroDivisionError:
#     print("Error: Division by zero is not allowed.")
# except Exception as e:
#     print(f"An unexpected error occurred: {e}")
# else:
#     print("No errors occurred.")
# finally:
#     print("This will always be printed")
#
#
# print("Program Ended")


