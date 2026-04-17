# class Chai:
#     pass

# class ChaiTime:
#     pass

# print(type(Chai))
# print(type(ChaiTime))

# ginger_tea = Chai()
# bhavisya =ChaiTime()

# del ginger_tea
# print(type(ginger_tea))

# print(type(ginger_tea) is Chai)
# print(type(bhavisya) is ChaiTime)

# class Car:
#     def __init__(self,brand,model,year):#constructor
#         self.brand = brand
#         self.model = model
#         self.year =year
#     def display_info(self):#when function is defined in inside the class then it is called a method
#         print(f"brand :{self.brand}, model:{self.model},year:{self.year}")
# car1 = Car("Toyota","Camry",2020)
# car1.display_info()# it will print the information of the car which is brand : Toyota ,Model : camry ,year ;2020

# class Car:
#     def __init__(self,brand,model,year):#constructor
#         self.brand = brand
#         self.model = model
#         self.year =year
# car1 = Car("Toyota","Camry",2020)
# print(car1.brand)
# print(car1.model)
# print(car1.year)

# #modify the properties/attributes of the class using the object
# car1.year =2021
# print(car1.year)

# #delete the properties/attributes of the class using the object
# # del car1.model
# # print(car1.model)

# #add a new property/attributes of the class using the object
# car1.color ="red" 
# print(car1.color)

# this is __str__ method which is used to return a string representation of the object
class Person:
    def __init__(self, name, age,city,country):# this is a contructor which is used to initialize the attribute
        self.name= name# self is used to refer to the current object of the class
        self.age = age
        self.city =city
        self.country= country
    def __str__(self):
        return f"Name:{self.name}, Age : {self.age},City:{self.city},Contry:{self.country}"
p1 = Person("Ayush",20, "Delhi","India")
print(p1)# IT WILL PRINT THE STRING REPRESENTATION OF THE OBJECT WHICH IS NAME : Doreamon,Age : 20 ,country:india

class Person:
    def __init__(self, name, age,city,country):# this is a contructor which is used to initialize the attribute
        self.name= name# self is used to refer to the current object of the class
        self.age = age
        self.city =city
        self.country= country
    