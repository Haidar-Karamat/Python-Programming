comapany = ['Aaple', 'LG', 'Ford', 'tesla', 'nokia']
print(comapany)
#print by indexing 0-->n-1, n is no og elelment
print(comapany[1])




print(comapany[3].title()) # tilte use to uppercase first word of string tesla-->Tesla
print(comapany[-1])
print(f"Smartphone company is {comapany[0].title()}")



comapany.append('samsung') #append add elelment in a last of list
print(comapany)



# add element by index
comapany[3] = 'Asus'
print(comapany)

# insert method
comapany.insert(2, 'fedex')
print(comapany)

#revoming element
del comapany[5]
print(comapany)


#pop remove last element in the list
pop_element = comapany.pop()
print(comapany)

#removing by item

comapany.remove('LG')
print(comapany)

#sort metod ---> organizing element in alphabetical order
comapany.sort()
print(comapany)

comapany.sort(reverse=True)
print(comapany)

#reverse 
comapany.reverse()
print(comapany)