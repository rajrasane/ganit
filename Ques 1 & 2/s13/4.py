import numpy as np

# Z-axis rotation matrix (90 degrees / pi/2 implicitly used in manual's example)
R = [[0, -1, 0], 
     [5]]

line = [, [5]]

print("Rotated 3D Line points:")
for p in line:
    print(np.dot(R, p))
