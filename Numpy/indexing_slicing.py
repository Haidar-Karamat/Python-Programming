import numpy as np
#python list indexing
#arr = [12, 45, 78]
#print(arr[0:2])

#numpy
arr = np.array([12, 45, 78])
print(arr[1])
print(arr[-1])
print(arr[0:2])

a = np.array([[12, 45, 78], [3, 90, 31], [9, 43, 70]])
print(a)
print(a[1])
print(a[2,1])
print(a[0:3,2])
print(a[1:3,1])
print(a[-1])
print(a[-1, 1:3])
print(a[:,0:2])