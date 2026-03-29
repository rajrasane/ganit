# Import required libraries
import numpy as np
import matplotlib.pyplot as plt

# Generate values for x and y
x = np.linspace(-6, 6, 100)
y = np.linspace(-6, 6, 100)

# Create meshgrid
X, Y = np.meshgrid(x, y)

# Compute ripple surface function
# Add small value to avoid division by zero at (0,0)
Z = np.sin(X**2 + Y**2) / (X**2 + Y**2 + 1e-6)

# Create 3D figure
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Plot surface
ax.plot_surface(X, Y, Z)

# Add title
ax.set_title("Ripple Surface")

# Display plot
plt.show()