import numpy as np
import matplotlib.pyplot as plt

# Original polygon vertices
poly = np.array([
    [3, 4, 5, 4, 2, 3],     
    [3, 6, 4, 2, 2, 3]   # y-coordinates
])

# Translation factors (x = -2, y = 1)
t = np.array([[-2], [1]])

# Apply translation
new_poly = poly + t

# Plot original polygon
plt.plot(poly[0], poly[1], label="Original")

# Plot translated polygon
plt.plot(new_poly[0], new_poly[1], label="Translated")

# Labels and legend
plt.title("Polygon Translation")
plt.legend()

plt.show()