#numpy.meshgrid() function
#The numpy.meshgrid() function is used to get coordinate matrices from coordinate vectors.
#Make N-D coordinate arrays for vectorized evaluations of N-D scalar/vector fields over N-D grids, given one-dimensional coordinate arrays x1, x2,…, xn.

#Syntax-numpy.meshgrid(*xi, **kwargs)


import numpy as np
ab, ac = (4, 2)
b = np.linspace(0, 1, ab)
c = np.linspace(0, 1, ac)
bd, cd = np.meshgrid(b, c)
print(bd)
print(cd)


#import matplotlib.pyplot as plt
#import numpy as np
#a = np.arange(-4, 4, 0.1)
#b = np.arange(-4, 4, 0.1)
#aa, bb = np.meshgrid(a, b, sparse=True)
#c = np.sin(aa**2) / (aa**2 + bb**2)
#m = plt.contourf(a,b,c)
#plt.show()

#umpy.mgrid() function The numpy.mgrid() function is used to get a dense multi-dimensional 'meshgrid'.
# The dimensions and number of the output arrays are equal to the number of indexing dimensions. If the step length is not a complex number, then the stop is not inclusive.

#Syntax- numpy.mgrid = <numpy.lib.index_tricks.nd_grid object>
argrid = np.mgrid[0:4, 0:4]
print(argrid)

#The numpy.ogrid() function is used to create multi-dimensional open grids, where the start, end, and number of points for each dimension can be specified

#Syntax - numpy.ogrid = <numpy.lib.index_tricks.nd_grid object>

from numpy import ogrid
ogarr = ogrid[0:4,0:4]
print(ogarr)