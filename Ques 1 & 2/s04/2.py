'''1]ii) Apply each of the following transformations on the point P [ 3, −1].  '''

from sympy import *

P = Point(3,-1)

# a) Reflection through Y-axis
print(P.transform(Matrix([[-1,0,0],[0,1,0],[0,0,1]])))

# b) Scaling in X and Y (1/2 and 3)
print(P.scale(1/2,3))

# c) Shearing in X and Y (-2 and 4)
# WRONG ORDER
P1 = P.transform(Matrix([[1,-2,0],[0,1,0],[0,0,1]]))  # X first
P2 = P1.transform(Matrix([[1,0,0],[4,1,0],[0,0,1]]))  # Y next
print(P2)

# d) Rotation by 60 degree
print(P.rotate(pi/3))