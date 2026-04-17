# Non local variable in nested fiunction 
# def myfunc1():
#     x = "Simran"
#     def myfunc2():
#         global x
#         x ="Hello"
#     myfunc2()
#     return x
# print(myfunc1())
# print(36/4)
# print(10>>2)
# print(10<<3)
# print(10^35)
# print(10>>20)
# print(30<<50)

# a = ["simran","karina","shivani"]
# print(a)

# a =["apple","banana","cherry","mango","greapes"]
# print()

# a =["apple","banana","cherry","mango","greapes"]
# if "apple" in a:
#     print("apple is in list")
# else :
#     print("not present in list")

# a =["apple","banana","cherry","mango","greapes"] 
# print(len(a))

# for i in a:
#     print(i)

# print(type(a))
# print(a[0])

# a =["apple","banana","cherry","mango","greaps","karina"] 
# # a.append("Simarn")
# # print(a)

# # a.pop(4)
# # print(a)

# a.remove("cherry")
# print(a)

# a = int(input("enter any number :"))
# for a in range(1,a):
#   print(a)

# a = int(input('enter any number'))
# for i in a:
#   i+=1
#   print(i)

# x = int(input("enter number"))
# i=1
# while i <= x:
#     print (i)
#     i += 1

# username = input("Enter username: ")
# password = input("Enter password: ")
# if "@" in username and password == "xyz":
#     print("Login successful")
# else:
#     print("Login failed")

def uservaliadtion():
    username = input("Enter username: ")
    password = input("Enter password: ")
    if "@" in username and password == "xyz":
        print("Login successful")
    else:
        print("Login failed")

uservaliadtion()