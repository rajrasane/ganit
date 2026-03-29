# Import required libraries
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Generate values for x and y in range -5 to 5
x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)

# Create meshgrid
X, Y = np.meshgrid(x, y)

# Define function z = sin(x) + cos(y)
Z = np.sin(X) + np.cos(Y)

# Create 3D figure
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Plot surface with colormap
ax.plot_surface(X, Y, Z, cmap='viridis')

# Add title
plt.title("3D Surface Plot of z = sin(x) + cos(y)")

# Display plot
plt.show()