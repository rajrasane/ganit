import numpy as np
import matplotlib.pyplot as plt

# Parameters
r = 3   # radius
h = 5   # height

# Create mesh
theta = np.linspace(0, 2*np.pi, 50)
z = np.linspace(0, h, 50)
theta, z = np.meshgrid(theta, z)

# Cylinder equations
X = r * np.cos(theta)
Y = r * np.sin(theta)
Z = z

# Plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(X, Y, Z)

# Title
ax.set_title("3D Cylinder (r=3, h=5)")

plt.show()