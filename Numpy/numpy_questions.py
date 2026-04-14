import numpy as np
print(np.__version__)

#Q1-check element in array are zero or not
zerocheck= np.array([12, 4, 6, 0, 30])
print('original arr', zerocheck)
print('Zero check arr', np.all(zerocheck))

#Q2-check element in array are non-zero or not
zerocheck= np.array([12, 4, 6, 12, 30])
print('original arr', zerocheck)
print('Non-Zero check arr', np.any(zerocheck))

#Q3-check element in array are finite or not

a = np.array([1, 0, np.nan, np.inf])
print("original array", a)
print(np.isfinite(a))

#4-check element in array are complex scalar
ar = np.array([1+1j, 1+0j, 4.5, 3, 2, 2j])
print("original array", ar)     
print('Is complex', np.iscomplex(ar))
print('Is Scalar', np.isscalar([3.1]))
print('Is Scalar', np.isreal(ar))

#Q5Write a NumPy program to create an element-wise comparison (greater, greater_equal, less and less_equal) of two given arrays.
a1 = np.array([12, 34, 67, 89])
a2 = np.array([1, 340, 607, 89])
print("Is Greater", np.greater(a1, a2))
print("Is Greater-Equal", np.greater_equal(a1, a2))         
print("Is Less", np.less(a1, a2))
print("Is Less-Equal", np.less_equal(a1, a2))

#Q6-Write a NumPy program to create an array of 10 zeros, 10 ones, and 10 fives. 
arr1 = np.zeros(10, dtype=int)
print("Ten zeroes", arr1)
arr2 = np.ones(10, dtype=int)
print("Ten zeroes", arr2)
arr3 = np.ones(10, dtype=int) * 5
print("Ten zeroes", arr3)

#Q7- Write a NumPy program to create an array of all even integers from 30 to 70.
import numpy as np
ar = np.array([x for x in range(30, 71) if x%2==0])
print(ar)

#Q8- Write a NumPy program to create a 3x3 identity matrix.

iden = np.eye(3, dtype=int)
print(iden)

#Q9 - Write a NumPy program to generate a random number between 0 and 1.

randnum = np.random.normal(0, 1, 1)
print("Random number between 0 and 1-", randnum)

#Q10- Write a NumPy program to create a vector with values ​​ranging from 15 to 55 and print all values ​​except the first and last.

v = np.arange(15, 55)
print("Original vector-", v)
print("Except first and last value-", v[1:-1])

#Q11 - Write a NumPy program to create a 3X4 array and iterate over it.

mat = np.arange(12).reshape(3, 4)
print("Original array-",mat)
for element in mat.flat:
    print("Element wise", element)

#Q12- Write a NumPy program to create a vector of length 10 with values evenly distributed between 5 and 50.

vac = np.linspace(10, 50, 5, dtype=int)
print(vac)

#Q13 - Write a NumPy program to create a vector with values from 0 to 20 and change the sign of the numbers in the range from 9 to 15.

v1 = np.arange(21)
print("Original arr-", v1)
v1[(v1 >= 9)&(v1 <= 15)] *= -1
print("After sign change in the range of 9 to 15-", v1)

#Q14- Write a NumPy program to multiply the values of two given vectors.

mat1 = np.array([12, 5, 90, 30])
print("Array 1-", mat1)

mat2 = np.random.randint(0, 100, 4)
print("Araay 2-", mat2)

result = mat1 * mat2
print("Resultant multiplication array", result)

#Q15- Write a NumPy program to create a 3x4 matrix filled with values from 10 to 21

x = np.arange(10, 22).reshape(3, 4)
print(x)

#Q16 - Write a NumPy program to find the number of rows and columns in a given matrix.

print("The number of rows and columns(r, c)-",x.shape)

#Q17 - Write a NumPy program to create a 10x10 matrix, in which the elements on the borders will be equal to 1, and inside 0.
s = np.ones((10, 10))
s[1:-1, 1:-1] = 0
print(s)

#Q18 - Write a NumPy program to create a 5x5 zero matrix with elements on the main diagonal equal to 1, 2, 3, 4, 5.
d = np.diag([1, 2, 3, 4, 5])
print(d)

#Q19 - Write a NumPy program to create a 4x4 matrix in which 0 and 1 are staggered, with zeros on the main diagonal

a = np.diag([0, 0, 0, 0])
a[::2, 1::2] = 1
a[1::2, ::2] = 1
print(a)

#Q20 - Write a NumPy program to create a 3x3x3 array filled with arbitrary values.

w = np.random.random((3, 3, 3))
print(w)  

#Q21 - Write a NumPy program to compute the sum of all elements, the sum of each column and the sum of each row in a given array.
mat = np.arange(10, 26).reshape(4, 4)
print("Original matrix", mat)
print("Sum of every element:-", np.sum(mat))
print("Sum of every columns:-", np.sum(mat, axis=0))
print("Sum of every rows:-", np.sum(mat, axis=1))

#Q22 - Write a NumPy program to compute the inner product of two given vectors.
v1 = np.array([12, 5])
v2 = np.array([2, 4])
print("Dot product-", np.dot(v1, v2))

#Q23 - Write a NumPy program to add a vector to each row of a given matrix.

mat = np.arange(1, 10).reshape(3, 3)
print("Original mat-", mat)
v = np.array([2, 1, 0])
print("Original vec-", v)

result =    np.empty_like(mat)

for i in range(3): #3 because no.of rows
    result[i: ] = mat[i: ] + v  

print("Resultant addition-", result)

#Q24 - Write a NumPy program to multiply two given arrays of the same size element-by-element.
import numpy as np
a1 = np.array([12, 4, 6])
a2 = np.array([3, 5, 4])
resultant = a1 * a2

print("Resultant array-", np.multiply(a1, a2))
print("Resultant array-", resultant)

#Q25 - Write a NumPy program to create a three-dimensional array with the shape (3,5,4) and set it to a variable.

a3d = np.arange(10, 70).reshape(3, 4, 5)
print("Require 3D array:", a3d) 

#26 - Write a NumPy program to sort a given array by row and column in ascending order.
x = np.random.randint(13, 90, (3, 3))
print("Original arr", x)
print("Sorted by rows-", np.sort(x))
print("Sorted by colums-", np.sort(x, axis=0))

#Q27 - Write a NumPy program to create a 4x4 array with random values. Create an array from the said array swapping first and last rows.
arr = np.random.randint(20, 36, (4, 4))
print("Original array-", arr)
arr[[0 , -1],:] = arr[[-1, 0],:]
print("After swapping-", arr)