#functions
# def myfunction():
#     print("this is my function")

# myfunction()

# def temperatureConvertor(fahrenheit):
#     celsius = (fahrenheit - 32) * 5.0/9.0
#     print(celsius)
#     return celsius
# print(temperatureConvertor(100))

# def greetUser(name):
#     print("Hello " + name + " ,welcome to python programming")
# greetUser("Jhon")

# #======================================pass statement==================================================
# def myfunction():
#     pass
# myfunction()

# def show_add(a,b):
# #     print(a+b)
# def addtwonumber(a,b):
#     return a+b 

# # calling the function 
# # x= show_add(5,10)
# # print(x)

# y=addtwonumber(5,10)
# print(y)

# #===========multiple arguments==================================
# def newfunction(name):
#     print("hello " + name)

# newfunction("Alice")
# newfunction("Simran")
# newfunction("Deepak")

#================================= parametars and arguments ======================================
# def teachStudent(subjects):#parameter
#     print("Today we are learning " + subjects)
# teachStudent("Pyhton") # arguments

# # ==================================multiple parameters and arguments ==============================
# def joinNmame(fanme, lname):
#     print(fanme + " " + lname)
# joinNmame("Jhon", "Doe")

# ================default parameter values =========================
# def greet(name,greetings ="Hello"):
#     print(greetings + " " + name )
# greet("Alice") #Uses default greetings
# greet("Bob","Hi") # overrides default greetings

# def newFunction(animal, name):
#     print("I have a ," , animal)
#     print("My" + animal + "name is " +  name)
# newFunction(animal= "dog" , name = "Buddy")

#=======passing different data types to a function ===================
# def myfunction(fruits):
#     for fruit in fruits :
#         print(fruit)
# myfruits =[ "aaple" , "banana" , "cherry"]
# myfunction(myfruits)

#=================================================Functions can pass values using the return statement================================= 
# def add(a,b):
#     return a + b
# result = add(5 ,10)
# print(result)

# def myfunction(fruits):
#    for fruit in fruits :
#        print(fruit)
# myfruits =[ "aaple" , "banana" , "cherry"]
# myfunction(myfruits)

# =====================================#print==================
# def show_add(a,b):
#      print(a+b)
# x= show_add(5,10)
# print(x)

# #return
# def addtwonumber(a,b):
#       return a+b 
# y=addtwonumber(5,10)
# print(y)

# def addtwonumber(a,b):
#       result =a+b
#       print(result)
# addtwonumber(5,10)

#===========================args and kwargs==================================
# def myFunctions(*alphabets):
#     print("The first alphabet is " + alphabets[2])
# myFunctions("A","B" ,"C")

# def greetFunction(*names):
#     for name in names:
#         print("Hello",name)
# greetFunction("simran","karina","shiavni","isha")

# def myFunction(*numbers):
#     total = 0
#     for number in numbers:
#         total += number
#     return total
# print(myFunction(1,2,3,4))
# print(myFunction(10,20,30))
# print(myFunction(5))

#=====================================================finding the maximum number ===================================================
# def findmax(*numbers):
#     if len(numbers)==0:
#         return None 
#     maximum_num =numbers[0]
#     for num in numbers:
#         if num > maximum_num:
#             maximum_num=num
#     return maximum_num
# print(findmax(1,5,7,9,2))       

# def myFunction(**kids):
#     print("His first name is " + kids["fname"] + " and last name is " + kids["lname"])
# myFunction(fname = "jhon" ,lname= "Doe")
# myFunction(fname = "Simran" ,lname= "Lamhiyan")

def myAnotherFunction(title,*args,**kwargs):
    print("Title :" + title)
    print("Arguments:" , args)
    print("keword arguments : ", kwargs)
myAnotherFunction("My function",1,2,3, name ="Alice" , age = 30)