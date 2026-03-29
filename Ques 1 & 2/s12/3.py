'''2]i)  Write a python program in 3D to rotate the point (1, 0, 0 ) through XZ− plane in clockwise    
direction  (rotation through Y− axis by an angle of 90◦ ). '''

from sympy import *

# Point
P = Matrix([1, 0, 0])

# Rotation about Y-axis by 90°
R = Matrix([[cos(pi/2), 0, sin(pi/2)],
            [0, 1, 0],
            [-sin(pi/2), 0, cos(pi/2)]])

P_new = R * P

print("Rotated Point:", P_new)