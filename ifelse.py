# num1 = int(input("Enter First number:"))
# num2 = int(input("Enter Second number:"))
# operator = input("enter operator(+,/,*,-):")
# if operator == "+":
#     print(num1+num2)
# elif operator == "-":
#     print(num1-num2)
# elif operator == "*":
#     print(num1*num2)
# elif operator == "/":
#     print(num1/num2)
# else :
#     print("invalid operator")

#=========================write a login system that takes username and password as input and checks if they are 
# username = input("Enter username: ")
# password = input("Enter password: ")
# if username == "admin" and password == "password" :
#     print("Login successful")
# else:
#     print("Login failed")

#====================program of a score card using if else=======================
# score = int(input('Enter your score:'))
# if score >= 90:
#     print("You got a Grade A")
# elif score >= 80:
#     print("You got Grade B")
# elif score >= 70:
#     print("You got Grade C")
# elif score >= 60:
#     print("You got Grade D")
# else:
#     print("Better Luck Next Time. You got Grade F.")

#===================shorthand of if else statements==================================
# age = int(input("Enter your age:"))
# if age >= 18:
#     print("You are eligible to vote")
# else :
#     print ("You are not eligible to vote")

#========================== find the max value using shorthand of if else statements
# a = int(input("Enter fiest number:"))
# b = int(input("Enter second number:"))

# max_value = a if a>b else b
# print("The maximum value is :", max_value)

#========================================== python logical operators in if else conditions==============
# a = int(input("Enter first number:"))
# b = int(input("Enter second number:"))

# if a>0 and b>0:
#     print("Both numbers are positive")
# elif a > 0 or b>0:
#     print("At least one number are non - positive")
# else:
#     print("both are non-positive numbers")

# ============================Nested if else statements=============================
# age =int(input("Enter your age :"))
# if age >=18 :
#     if age >= 21 :
#         print("You are eligible to vote and drink water")
#     else :
#         print("You are elogible to vote and not to drink water")
# else :
#     print("You are not eligible to vote or drink water")

# if else condition using the pass statement
# age =int(input("Enter your age :"))
# if age >=18 :
#         pass # this is placeholder for future
#         # print("You are eligible to vote ")
# else :
#         print("you are not eliogible for vote")

#==========Match case statement in python 3.10 and above========
# day = input ("Enter a day of week:")
# match day :
#         case "Monday":
#             print("Today is Monady")
#         case "Tuesday":
#             rint("Today is Tuesady")
#         case "Wednesday":
#             print("Today is Wdnesady")
#         case "Thursday":
#             print("Today is Thursady")
#         case "Friday":
#             print("Today is Friady")
#         case "Saturday":
#             print("Today is Saturady")
#         case "Sunday":
#             print("Today is Sunady")
#         case _:
#           print("Invalid day of the week")

#====================combine value using the pipe operator in the match case statement======
day = input("Enter a day of the week: ")
match day:
    case "Monday" | "Tuesday" | "Wednesday" :
        print("You are in the first three days of the week")
    case "Yellow" | "Cyan" | "Magwnta" :
        print("You entered a secondery color")
    case _ :
        print("You entered a different color")