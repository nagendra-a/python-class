# #=================================define a class==========================================
# class Myclass:
#     x = 5
# print(Myclass)# it will print the class name nad the memory location of the class
# print(Myclass.x)# it will print the value of x which is 5

# #================================this is object creation in a class======================
# class anotherclass: # class 
#     x = 5 # this is an attribut eof the class.
# p1 = anotherclass() # creating an object of the class.
# print(p1.x) # it will print the value of x which is 5.

class Person:
    def __init__(self, name, age):# this is a contructor which is used to initialize the attribute
        self.name= name# self is used to refer to the current object of the class
        self.age = age
        
    
    def myfunc(self):
        print("Hello my name is " + self.name + "and I am " + str(self.age) + "years old.")
p1 =Person("Ayush",20) # creating an object of the class and passing the values to the constructor
del p1
p1.myfunc() # calling the method of the class using the object