# class Car :
#     def __init__(self , name , max_speed):
#         self.name = name
#         self.max_speed = max_speed

#     def move(self):
#         print("Drive")

# class Boat :
#     def __init__(self , name , max_speed):
#         self.name = name
#         self.max_speed = max_speed

#     def move(self):
#         print("Sail")

# class Plane :
#     def __init__(self , name , max_speed):
#         self.name = name
#         self.max_speed = max_speed

#     def move(self):
#         print("Fly")

# car1 =Car("Ford" ,"Mustang")
# boat1 = Boat("Boat McBoatface" , "30 knots")
# plane1 = Plane("Boeing" , "747")

# for x in (car1,boat1,plane1):
#     x.move()


# class Datascience:
#     # def area(radius):
#     #     return(3.14*radius*radius)
#     def area(self,lenght=12,breadth=26):
#         return(lenght*breadth)
# obj1 = Datascience()
# l = int(input("enter length of a rectangle:"))
# b = int(input("enter breadth of the rectangle:"))
# print("Area of rectagle:",obj1.area(l))
# print("Area of rectagle:",obj1.area())
# print("Area of rectagle:",obj1.area(14))
# print("Area of rectagle:",obj1.area(19,12))

# class Datascience:
#     def area(self,length=19,breadth=26):
#         self.length=length
#         self.breadth=breadth
#         return length*breadth
# class AI(Datascience):
#     def perameter(self):
#         return 2*(self.length + self.breadth)
# obj = AI()
# l = int(input("Enter length of tectangle:"))
# b = int(input("Enter breadth of a rectangle:"))
# print(f"area of rectangle: {obj.area(l,b)}")
# print(f"perameter of rectangle: {obj.perameter()}")

#multiple inheritence
from math import *
class circle:
    def __init__(self,radius):
        self.radius = radius
class area(circle):
    def cirarea(self):
        return 3.14*self.radius*self.radius
class circumference(area):
    def circumf(self):
        return 2*3.14*self.radius
radius = float(input("enter circle radius:"))
obj=circumference(radius)
print(f"Area of circle: {obj.cirarea()}")
print(f"Circumference of circle: {obj.circumf()}")