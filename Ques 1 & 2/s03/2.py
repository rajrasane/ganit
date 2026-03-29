'''1]ii) Write a python program to apply the following transformations on the point (−2, 4) '''

from sympy import *

P = Point(-2,4)

# a) Shearing in Y direction by 7
print(P.transform(Matrix([[1,0,0],[7,1,0],[0,0,1]])))

# b) Scaling in X and Y (7/2 and 7)
print(P.scale(7/2,7))

# c) Shearing in X and Y (4 and 7)
# First X-shear
P1 = P.transform(Matrix([[1,4,0],[0,1,0],[0,0,1]]))
# Then Y-shear
P2 = P1.transform(Matrix([[1,0,0],[7,1,0],[0,0,1]]))
print(P2)

# d) Rotation by 60 degree
print(P.rotate(pi/3))