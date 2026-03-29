'''2]ii) Write a Python program to shear a square. '''

import numpy as np 
import matplotlib.pyplot as plt 
sq=np.array([[0,1,1,0,0],[0,0,1,1,0]]) 
sh=np.array([[1,1],[0,1]]) 
new=sh@sq 
plt.plot(sq[0],sq[1]) 
plt.plot(new[0],new[1]) 
plt.show() 