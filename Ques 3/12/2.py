# Import required libraries
import numpy as np
import matplotlib.pyplot as plt

# Define rotation matrix (90° rotation about Z-axis)
R = [
    [0, -1, 0],
    [1,  0, 0],
    [0,  0, 1]
]

# Define original point
p = [1, 0, 0]

# Apply rotation
rp = np.dot(R, p)

# Create 3D plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Plot original and rotated points
ax.scatter(*p, label='Original Point')
ax.scatter(*rp, label='Rotated Point')

# Add legend and title
ax.set_title("3D Rotation of a Point")
ax.legend()

# Display plot
plt.show()