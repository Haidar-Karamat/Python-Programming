#numpy.loadtxt() function - The numpy.loadtxt() function is used to load data from a text file into a numpy array. Each row in the text file must have the same number of values. 
#This function can handle a wide range of text file formats and can skip comments and header rows.

#Syntax - numpy.loadtxt(fname, dtype=<class 'float'7gt;, comments='#', delimiter=None, converters=None, skiprows=0, usecols=None, unpack=False, ndmin=0, encoding='bytes')

import numpy as np
from io import StringIO

try:
    a = StringIO(u"1.0 2.0 3.0\n4.0 5.0 6.0")
    file = np.loadtxt(a)
except Exception as e:
    print(f"File not found: {e}")

print(file)


b = StringIO(u"M 45 85\nF 36 47")
f =  np.loadtxt(b, dtype={'names': ('gender', 'age', 'weight'),   'formats': ('S1', 'i4', 'f4')})
out = np.array([(b'M', 45, 85.0), (b'F', 36, 47.0)],  dtype=[('gender', 'S1'), ('age', '<i4'), ('weight', '<f4')])
print(out)