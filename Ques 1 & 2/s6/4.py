'''2]ii) Write a Python program to plot a saddle surface of the function   𝑧 = 𝑥2 − 𝑦2. '''

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5, 5, 50)
y = np.linspace(-5, 5, 50)

x, y = np.meshgrid(x, y)
z = x**2 - y**2

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(x, y, z)

plt.title("Saddle Surface: z = x^2 - y^2")
plt.show()