'''Using sympy declare the points A(0, 2), B(5, 2), C(3, 0) check whether these points are collinear.
Declare the line passing through the points A and B, find the distance of this line from point C.'''

from sympy import *
import math

A = Point(0,2)
B = Point(5,2)
C = Point(3,0)

# Check collinearity
print(Point.is_collinear(A,B,C))

# Distance between A and B
print(math.dist((0,2),(5,2)))

# Line through A and B
line = Line(A,B)

# Distance from point C to line AB
print(line.distance(C))