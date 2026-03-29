# Import required libraries
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Generate polar coordinates
theta = np.linspace(0, 2 * np.pi, 100)
r = np.linspace(0, 5, 50)

# Create meshgrid
R, Theta = np.meshgrid(r, theta)

# Convert polar to Cartesian coordinates
X = R * np.cos(Theta)
Y = R * np.sin(Theta)

# Define Z values
Z = np.sin(R)

# Create 3D figure
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Plot circular wireframe
ax.plot_wireframe(X, Y, Z)

# Add title
plt.title("Circular Wireframe")

# Display plot
plt.show()