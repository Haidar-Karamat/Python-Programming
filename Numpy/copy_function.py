#The copy() function can be useful when you want to make changes to an array without modifying the original array. For example, if you want to perform a series of operations on an array and keep the original array intact, you can create a copy of the original array using the copy() function and perform the operations on the copy. 
#This can also be useful when you want to pass a copy of an array to a function without modifying the original 

#Syntax-numpy.copy(a, order='K')

import numpy as np
a = np.array ( [2, 3, 4])
b = a
c = np.copy(a)
a[0] = 15
a[1] = 7055
print(b[0] == b[0])
print(a)
print(a[0] == c[0])
print(a[0] == b[0])
    
