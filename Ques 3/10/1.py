# Import required libraries
import numpy as np
import matplotlib.pyplot as plt

# Generate spherical coordinates
theta = np.linspace(0, 2 * np.pi, 50)
phi = np.linspace(0, np.pi, 50)

# Create meshgrid
theta, phi = np.meshgrid(theta, phi)

# Radius of sphere
r = 5

# Convert spherical coordinates to Cartesian coordinates
X = r * np.sin(phi) * np.cos(theta)
Y = r * np.sin(phi) * np.sin(theta)
Z = r * np.cos(phi)

# Create 3D figure
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Plot the surface of the sphere
ax.plot_surface(X, Y, Z)

# Add title
ax.set_title("3D Sphere of Radius 5")

# Display plot
plt.show()