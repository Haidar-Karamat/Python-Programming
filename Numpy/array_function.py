import numpy as np

#The numpy.array() function is used to create an array. This function takes an iterable object as input and returns a new NumPy array with a specified data type (if provided) and shape.
#The array() function is useful when working with data that can be converted into an array, such as a list of numbers. It is often used to create a NumPy array from an existing Python list or tuple


#Syntax-numpy.array(object, dtype=None, copy=True, order=’K’, subok=False, ndmin=0)
arr = np.array([12, 5, 90])
print(arr)
arr = np.array([12, 5, 90], dtype=float)
print(arr)
arr = np.array([12, 5, 90], dtype=bool)#Many data type support in numpy
print(arr)

zx = np.array([[8, 90, 32], [45, 82, 21]], dtype=float)
print(zx)
zx = np.array([[8.0, 90, 32], [45, 82.23, 21]], dtype=int)
print(zx)

#Accessing structured array elements

a = np.array([(2,4),(5,6)], dtype=[('x', '<i4'), ('y','i4')])
print(a['y'])
print(a['x'])

#Creating NumPy Arrays from Matrix Objects
mat = np.array(np.asmatrix('2, 4, 7; 5, 6, 3; 9, 2, 1'))
print(mat)

#Creating a 4-Dimensional Array using ndmin parameter
dim = np.array([2, 4, 6], ndmin=4)
print(dim)

#Converting matrices to arrays with subok parameter
mat = np.array(np.asmatrix('2, 4, 7; 5, 6, 3; 9, 2, 1'), subok=True)
print(mat)
mat = np.array(np.asmatrix('2, 4, 7; 5, 6, 3; 9, 2, 1'), subok=False)
print(mat)