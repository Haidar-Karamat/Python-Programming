import numpy as np
a = np.array([[12, 45, 78], [3, 90, 31], [9, 43, 70]])
#for rows in a:
#    for element in rows:
#        print(element)

for cell in a.flat:
    print(cell)


x = np.arange(6).reshape(3, 2)
y = np.arange(6, 12).reshape(3, 2)
print(x)
print(y)
print(np.vstack((x, y)))
print(np.hstack((x, y)))

a = np.arange(30).reshape(2, 15)
print(a)
print(np.hsplit(a, 3))
result = np.hsplit(a, 3)
print(result[0])
print(result[1])
print(result[2])
result = np.vsplit(a,2)
print(result[0])
print(result[1])

q = np.arange(12).reshape(3, 4)
print(q)

b = q > 4
print(b)
print(q[b])
q[b] = -1
print(q)