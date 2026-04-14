import numpy as np

#numpy.empty() function The numpy.empty() function is used to create a new array of given shape and type, without initializing entries. 
#It is typically used for large arrays when performance is critical, and the values will be filled in later

#Syntax - numpy.empty(shape, dtype=float, order='C')


em = np.empty(3)
print(em)
emp1 = np.empty(10)
print(emp1)

emp2 = np.empty([2, 3])
print(emp2)
emp3 = np.empty([2, 3], dtype=int)
print(emp2)


import numpy as np

# Define a custom data type
dt = np.dtype([('Employee Name:', np.str_, 16), ('Age:', np.int32), ('Salary:', np.float64)])

# Create an empty array with the custom data type
employee = np.empty((2, 3), dtype=dt)

# Print the array
print(employee)


#numpy.eye() function The eye() function is used to create a 2-D array with ones on the diagonal and zeros elsewhere.
#The eye() function is commonly used in linear algebra and matrix operations. It is useful for generating matrices to transform, rotate, or scale vectors. It can also be used in scientific computing for solving differential equations, optimization, and signal processing.

#Syntax - numpy.eye(N, M=None, k=0, dtype=<class 'float'>, order='C')

#Use to create identity and sparse matrix
import numpy as np
spmat = np.eye(3)
print(spmat)

eymat = np.eye(2, 3)
print(eymat)

#numpy.diag() function The numpy.diag() function creates a diagonal matrix or extracts the diagonal elements of a matrix. 
#It can also construct a diagonal array from a one-dimensional array.

#Syntax - numpy.diag(v, k=0)
import numpy as np
a = np.arange(12).reshape((4, 3))
print(np.diag(a))
print(np.diag(a, k=1))#k parameter specifies which diagonal to consider. k=0 refers to the main diagonal, k>0 for diagonals above it, and k<0 for diagonals below it.

a = np.array([1, 2, 3])
print(np.diag(a))

a = np.arange(12).reshape((4, 3))
print(np.diag(np.diag(a)))

#numpy.vander() function The numpy.vander() function returns a Vandermonde matrix of a given input array. 
#The Vandermonde matrix is a matrix with the elements of an input vector raised to different powers, where the power is determined by the position of the element in the vector

#Syntax - numpy.vander(x, N=None, increasing=False)
import numpy as np

arr1 = np.array([1, 2, 3, 4 ,5])
x = 5
van = np.vander(arr1, x)
print(van)

arr2 = np.array([6, 2, 7, 4 ,5])
x = 5
van = np.vander(arr2, x, increasing=True)
print(van)