'''1]ii) Write a python program to apply the following transformations on the point [−2, 4] 
a) Refection through Y− axis. 
     b)
  Scaling in X−coordinate by factor 6. 
c)  Scaling in Y−coordinate by factor 4.1. 
    d)
  Shearing in X direction by 7/2 units.
'''

import numpy as np

P = np.array([-2, 4])
print("Original:", P)

# a) Reflection about Y-axis
R = np.array([[-1,0],[0,1]])
P1 = np.dot(R, P)
print("After Reflection:", P1)

# b) Scaling in X by 6
Sx = np.array([[6,0],[0,1]])
P2 = np.dot(Sx, P1)
print("After Scaling X:", P2)

# c) Scaling in Y by 4.1
Sy = np.array([[1,0],[0,4.1]])
P3 = np.dot(Sy, P2)
print("After Scaling Y:", P3)

# d) Shearing in X (k = 7/2 = 3.5)
Sh = np.array([[1,3.5],[0,1]])
P4 = np.dot(Sh, P3)
print("After Shearing:", P4)