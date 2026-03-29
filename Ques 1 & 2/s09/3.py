'''2]i) Write a Python program to translate a square. '''
import numpy as np 
import matplotlib.pyplot as plt 
sq=np.array([[0,1,1,0,0],[0,0,1,1,0]]) 
t=np.array([[2],[1]]) 
new=sq+t 
plt.plot(sq[0],sq[1]) 
plt.plot(new[0],new[1]) 
plt.show() 