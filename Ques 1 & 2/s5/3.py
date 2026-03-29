'''2]i) Write a Python program to draw concentric circles (3 circles).'''

import matplotlib.pyplot as plt

c1 = plt.Circle((0, 0), 1, fill=False)
c2 = plt.Circle((0, 0), 2, fill=False)
c3 = plt.Circle((0, 0), 3, fill=False)

fig, ax = plt.subplots()

ax.add_patch(c1)
ax.add_patch(c2)
ax.add_patch(c3)

ax.set_aspect('equal')
plt.xlim(-4, 4)
plt.ylim(-4, 4)

plt.show()