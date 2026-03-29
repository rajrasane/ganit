# Import required libraries
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Generate data
x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)

# Create meshgrid
X, Y = np.meshgrid(x, y)

# Define function for Z values
Z = np.sin(X) + np.cos(Y)

# Create 3D figure
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Plot dense wireframe
ax.plot_wireframe(X, Y, Z)

# Add title
plt.title("Dense Wireframe")

# Display plot
plt.show()