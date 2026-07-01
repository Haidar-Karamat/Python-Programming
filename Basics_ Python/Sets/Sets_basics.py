#------------------Sets is a unordered collection of unique element---------------


#declearation of set
#s = {'Muhammad', 'Isa', 'Musa', 'Sulaiman', 'Abraham'}
#print(type(s))
#num = [12, 45, 67, 2, 43]
#s = set(num)
#print(type(s))

#Declear dict

#d = {}
#print(type(d))

#operation of set
x = {1, 2, 45, 89}
y = {14, 1, 56, 45, 2, 80, 89}
x.add(23)
print(x)

#Union(|) of two sets
print(x|y)

#Intersection(&)
print(x&y)

#difference
print(x-y)

#subset(<)
print(x<y)


#Frozen_set:-can't add any element means frozen
fs = frozenset(y)
print(fs)
fs.add(7)
