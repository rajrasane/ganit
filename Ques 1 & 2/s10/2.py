'''1]ii) Write the Python program to apply each of the following transformation on the point  
P = [−2, 4]. 
a)  Rotation about origin through an angle 48 degree. 
b)  Scaling in X-coordinate by factor 2. 
c) Reflection through the line y = 2x – 3. 
d)  Shearing in X direction by 7 units. '''

from sympy import *

P = Point(-2, 4)
print("Original Point:", P)

# a) Rotation by 48 degrees
theta = 48 * pi / 180
P1 = Point(P.x*cos(theta) - P.y*sin(theta),
           P.x*sin(theta) + P.y*cos(theta))
print("After Rotation:", P1.evalf(3))

# b) Scaling in X by 2
P2 = Point(2*P1.x, P1.y)
print("After Scaling:", P2.evalf(3))

# c) Reflection about line y = 2x - 3
P3 = Point(P2.y/2, 2*P2.x - 3)
print("After Reflection:", P3.evalf(3))

# d) Shearing in X (k = 7)
P4 = Point(P3.x + 7*P3.y, P3.y)
print("After Shearing:", P4.evalf(3))