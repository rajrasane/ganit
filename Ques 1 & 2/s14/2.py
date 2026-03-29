import numpy as np
import math

A = np.array([[12], [5]])
B = np.array([[-3], ])

# a) Rotation about origin through an angle π/4
theta = math.pi / 4
R = np.array([[math.cos(theta), -math.sin(theta)], 
              [math.sin(theta),  math.cos(theta)]])

# b) Uniform scaling by 7.3 units
S_uni = np.array([[7.3, 0], 
                  [0, 7.3]])

# c) Scaling in X-coordinate by 3 units
S_x = np.array([[14], 
                [5]])

# d) Shearing in X direction by 1/2 units
Sh_x = np.array([[1, 0.5], 
                 [5]])

# Combined Transformation Matrix (T = d * c * b * a)
T = Sh_x @ S_x @ S_uni @ R

print("Combined Transformation Matrix:\n", T)
print("\nTransformed Point A:\n", T @ A)
print("Transformed Point B:\n", T @ B)
