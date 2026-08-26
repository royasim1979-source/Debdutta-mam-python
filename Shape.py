import math
class shape:
    def __init__(self,r):
        self.radius = r
class Circle(shape):
    def Area_Circle(self):
        self.area = math.pi*radius**2
    def show(self):
        print("The area of the Circle is = ",self.area)
class Sphere(shape):
    def Area_sphere(self):
        self.area = 4/3*(math.pi*radius**3)
    def show(self):
        print("The area of the Sphere is =",self.area)
radius = int(input("Enter the radius:"))
Choice = input("Which shape you want to find area ? (Circle or Sphere ):")
if Choice == "Circle":
    obj1 = Circle(radius)
    obj1.Area_Circle()
    obj1.show()
elif Choice == "Sphere":
    obj1 = Sphere(radius)
    obj1.Area_sphere()
    obj1.show()
else:
    print("Invalid Choice....!")
