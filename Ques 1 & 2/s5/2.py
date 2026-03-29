'''1]ii) Find the combined transformation of the line segment between the points A [4, −1] and    
B [3, 0] by using Python program for the following sequence of transformations:- '''

from sympy import *

A = Point(4,-1)
B = Point(3,0)

# a) Shearing in X (k=9)
M1 = Matrix([[1,9,0],[0,1,0],[0,0,1]])
A = A.transform(M1)
B = B.transform(M1)

# b) Rotation by pi
A = A.rotate(pi)
B = B.rotate(pi)

# c) Scaling in X by 2
A = A.scale(2,1)
B = B.scale(2,1)

# d) Reflection through y = x
line = Line(Point(0,0), Point(1,1))
A = A.reflect(line)
B = B.reflect(line)

print(A)
print(B)