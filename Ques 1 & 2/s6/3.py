'''2]i) Write a Python program using sympy to construct triangles using the following     
methods.  a) SSS – sides 3, 4, 5. 
b) ASA – angle = 30°, side = 1, angle = 30° 
c) SAS – side = 1, angle = 45°, side = 2. '''

from sympy import *
from sympy.geometry import *

# a) SSS Triangle (3,4,5)
t1 = Triangle(sss=(3,4,5))
print(t1)

# b) ASA Triangle (30°, 1, 30°)
t2 = Triangle(asa=(30, 1, 30))
print(t2)

# c) SAS Triangle (1, 45°, 2)
t3 = Triangle(sas=(1, 45, 2))
print(t3)
