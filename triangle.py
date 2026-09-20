import math
class triangle:
    def __init__(self,A,B,C,X,Y,Z):
        self.Side1 = A
        self.Side2 = B
        self.Side3 = C
        self.Angle1 = X
        self.Angle2 = Y
        self.Angle3 = Z
    def find_angle(self):
        self.val1 = math.tan(self.Angle1)
        self.val2 = math.tan(self.Angle2)
        self.val3 = math.tan(self.Angle3)
        return [self.val1,self.val2,self.val3]
class equilateral(triangle):
    def __init__(self,a):
        self.side = a
    def calArea(self):
        return (math.sqrt(3)/4)*math.pow(self.side,2)
    def perimeter(self):
        return 3*self.side
class scalene(triangle):
    def __init__(self,a,b,c):
        self.side1 = a
        self.side2 = b
        self.side3 = c
    def perimeter(self):
        return self.side1+self.side2+self.side3
    def calArea(self):
        self.s = (self.side1 + self.side2 + self.side3)/2
        return math.sqrt(self.s*(self.s - self.side1)*(self.s - self.side2)*(self.s - self.side3))
T1 = triangle(3,4,2,math.degrees(40),math.degrees(60),math.degrees(80))
print(T1.find_angle())
E1 = equilateral(6)
print(E1.calArea())
S1 = scalene(3,4,2)
print(S1.calArea())
