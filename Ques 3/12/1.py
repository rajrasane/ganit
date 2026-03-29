# Import required libraries
import matplotlib.pyplot as plt
import numpy as np

# 1. Define the original object (a square)
points = np.array([
    [1, 1, 3, 3, 1],  # X coordinates
    [1, 3, 3, 1, 1]   # Y coordinates
])

# 2. Define scaling matrix (scale by 2 in both directions)
scale = np.array([
    [2, 0],
    [0, 2]
])

# 3. Apply transformation
new_points = scale @ points

# 4. Plot original object
plt.plot(points[0], points[1], label="Original Object")

# 5. Plot transformed object
plt.plot(new_points[0], new_points[1], label="Scaled Object")

# Add legend and title
plt.legend()
plt.title("2D Scaling Transformation")

# Show plot
plt.show()