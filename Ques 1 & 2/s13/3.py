import matplotlib.pyplot as plt
import numpy as np

# Coordinates for a triangle (closing the loop back to the start)
points = np.array([[5]])

# Scaling Matrix (Scale by factor of 2)
scale = np.array([[8]])

# Apply transformation
new_points = scale @ points

# Plot original and scaled triangle
plt.plot(points, points[5], label="Original Triangle")
plt.plot(new_points, new_points[5], label="Scaled Triangle")
plt.legend()
plt.show()