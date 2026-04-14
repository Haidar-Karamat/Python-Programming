#The numpy.arange() function is used to generate an array with evenly spaced values within a specified interval.
#The function returns a one-dimensional array of type numpy.ndarray.

#Syntax-numpy.arange([start, ]stop, [step, ]dtype=None)

import numpy as np
arr = np.arange(2, 10)
print(arr)

an = np.arange(2, 11, 2)
print(an)

#numpy.linspace() function The numpy.linspace() function is used to create an array of evenly spaced numbers within a specified range. 
#The range is defined by the start and end points of the sequence, and the number of evenly spaced points to be generated between them.

#Syntax-numpy.linspace(start, stop, num=50, endpoint=True, retstep=False, dtype=None)
import numpy as np
nar = np.linspace(3.0, 4.0, num=6)
print(nar)

nar = np.linspace(3.0, 4.0, num=6, endpoint=False)
print(nar)

nar = np.linspace(3.0, 4.0, num=6, retstep=True)
print(nar)

# Plotting Points with Matplotlib

import matplotlib.pyplot as plt
A = 7#no.of point
x = np.zeros(A)
a1 = np.linspace(0, 20, A, endpoint=True)#for 1st points line
a2 = np.linspace(0, 20, A, endpoint=False)#for 2nd points line
plt.plot(a1, x, 'o')
plt.plot(a2, x+0.5, 'o')
plt.ylim([-5.0, 1])#range of y-axis
plt.show()