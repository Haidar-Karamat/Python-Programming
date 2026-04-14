import numpy as np
import time
import sys

#find size in byte
l = range(1000)
print(sys.getsizeof(5) * len(l)) #getsizeof() indicate size of any one element present in list

arr = np.arange(1000)
print(arr.size * arr.itemsize)#arr.size-total length of array and arr.itemsize - size of any one element

#find speed(time in ms)
SIZE = 10000000
l1 = range(SIZE)
l2 = range(SIZE)

a1 = np.arange(SIZE)
a2 = np.arange(SIZE)

#python list
start = time.time()
result = [(x+y) for x, y in zip(l1, l2)]
print("Python List took- ", (time.time()-start) * 1000)

#python numpy
start = time.time()
result = a1 + a2
print("Python numpy took- ", (time.time()-start) * 1000)