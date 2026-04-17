class Person:
    def __init__(self, name, age):# this is a contructor which is used to initialize the attribute
        self.name= name# self is used to refer to the current object of the class
        self.age = age
    def introduce(self):
        print(f"Hello , My name is {self.name} and I am {self.age} years old. ")
class Student(Person):
    pass
x = Student("Doreamon",28)
x.introduce()