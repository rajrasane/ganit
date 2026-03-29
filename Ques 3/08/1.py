import matplotlib.pyplot as plt
import numpy as np

# Plot 3D points
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Cube points
points = [(0, 0, 0), (1, 0, 0), (1, 1, 1)]

for p in points:
    ax.scatter(p[0], p[1], p[2])

ax.set_title("3D Cube Points")

plt.show()


# Rotation of point (1,0,0) about Z-axis (90°)
R = np.array([
    [0, -1, 0],
    [1,  0, 0],
    [0,  0, 1]
])

point = np.array([1, 0, 0])

rotated_point = np.dot(R, point)

print("Rotated Point:", rotated_point)