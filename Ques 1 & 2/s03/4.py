'''2]ii) Write a Python program to rotate a square by 90 degrees'''

import matplotlib.pyplot as plt
import numpy as np

# Original square
x = [1,3,3,1,1]
y = [1,1,3,3,1]

# Rotation matrix 90 degree
R = np.array([[0,-1],[1,0]])

points = np.array([x,y])

rotated = R.dot(points)

plt.plot(x,y)
plt.plot(rotated[0], rotated[1])

plt.show()
