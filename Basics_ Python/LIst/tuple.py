#tuple--> immutale list are called tuple , immutable means can't be change 
dimension = (10, 24)
print(dimension)
print(dimension[0])
print(dimension[1])
dimensions = (10, 24)
for dimension in dimensions:
    print(dimension)

#can't be change
dimensions = (10, 24)
dimensions[1] = 90
print(dimensions)    