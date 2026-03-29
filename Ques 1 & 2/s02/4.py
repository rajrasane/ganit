'''2]ii) Generate 3D surface Plot for the function f (x) = 𝑠in( x 2 + y 2 ) in the interval [0, 10]. '''

import numpy as np
import matplotlib.pyplot as plt

from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(0,10,50)
y = np.linspace(0,10,50)

X,Y = np.meshgrid(x,y)
Z = np.sin(X**2 + Y**2)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(X,Y,Z)

plt.show()