'''1]ii) Write a Python program to apply each of the following transformations on the point           
P [−2,4].  
a) Reflection through the line y = x + 2. 
b) Scaling in Y -coordinate by factor 2. 
c) Shearing in X direction by 4 units. 
d) Rotation about origin by an angle 60 degrees. '''

from sympy import *

# Given point
P = Point(-2, 4)
print("Original Point P:", P)

# a) Reflection about line y = x + 2
# (Using shifting method)
P1 = Point(P.y - 2, P.x + 2)
print("After Reflection (y = x + 2):", P1)

# b) Scaling in Y by 2
P2 = Point(P1.x, 2 * P1.y)
print("After Scaling in Y:", P2)

# c) Shearing in X direction (k = 4)
P3 = Point(P2.x + 4 * P2.y, P2.y)
print("After Shearing in X:", P3)

# d) Rotation by 60 degrees (π/3)
P4 = Point(P3.x*cos(pi/3) - P3.y*sin(pi/3),
           P3.x*sin(pi/3) + P3.y*cos(pi/3))
print("After Rotation (Final Point):", P4)