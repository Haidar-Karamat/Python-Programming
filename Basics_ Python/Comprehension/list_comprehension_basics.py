#-------------List comprehension provide a way to transform one list into another-----------------

#Normal method
#numlist = [2, 5, 6, 7, 10]
#even_list = []
#for i in numlist:
#    if i%2 == 0:
#        even_list.append(i)
#
#print(even_list)

#Comprehension method
#numlist = [2, 5, 6, 7, 10]
#even_list = [i for i in numlist if i%2==0]
#print(even_list)
#
#
#square_list = [i*i for i in numlist ]
#print(square_list)


s = set([1, 2, 3, 2, 4, 3, 5])#set-remove duplicate number in a list
print(s)
even = {i for i in s if i%2==0}
print(even)
