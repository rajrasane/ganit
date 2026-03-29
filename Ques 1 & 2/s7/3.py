'''2]i) Write a Python program to draw a pentagon. Also find angle at each corner. '''

import matplotlib.pyplot as plt
import numpy as np

# Define points of pentagon
theta = np.linspace(0, 2*np.pi, 6)

x = np.cos(theta)
y = np.sin(theta)

# Plot pentagon
plt.plot(x, y, marker='o')
plt.title("Pentagon")
plt.axis('equal')
plt.show()

# Angle at each corner
n = 5
angle = (n - 2) * 180 / n
print("Angle at each corner:", angle)