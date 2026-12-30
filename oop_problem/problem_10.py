## oop problem
# create clss shape with a method area dreive circle and rectangle method overide
import math


# Parent class
class Shape:
    def area(self):
        print("Calculate area")


# Child class
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        result = math.pi * self.radius * self.radius
        print("Area of circle:", result)


# Child class
class Rectangle(Shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        result = self.length * self.breadth
        print("Area of rectangle:", result)


# Objects
c1 = Circle(5)
r1 = Rectangle(10, 5)

# Calling methods
c1.area()
r1.area()
