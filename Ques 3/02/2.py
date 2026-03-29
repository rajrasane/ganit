import numpy as np
import matplotlib.pyplot as plt

# Create data in range -6 to 6
x = np.linspace(-6, 6, 50)
y = np.linspace(-6, 6, 50)
X, Y = np.meshgrid(x, y)

# Parabola equation
Z = X**2 + Y**2

# Plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(X, Y, Z)

# Title
ax.set_title("Surface Plot: z = x^2 + y^2")

plt.show()