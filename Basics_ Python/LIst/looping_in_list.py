prophets = ['mohammad', 'isa', 'musa', 'adam']
for prophet in prophets:
    print(prophet)
    print(f"Very famous Prophet {prophet.title()}")

#using range function 
for value in range(1, 11):
    print(value)

numbers = list(range(1, 101))
print(numbers)    
square = []
for value in range(1, 21):
    square.append(value**2)
print(square)

#some basics mathmatical function
print(min(square))
print(max(square))
print(sum(square))

#example of list comprehension
cube = [value**3 for value in range(1, 11)]
print(cube)

#slicing method
list_of_top = ['musk', 'bill', 'bezoz', 'warren', 'mark']
print(list_of_top[0:2])
print(list_of_top[1:4])
print(list_of_top[:3])
print(list_of_top[2:])
print(list_of_top[-1:])
print(list_of_top[-3:])

#looping through slicing
list_of_top = ['musk', 'bill', 'bezoz', 'warren', 'mark']
for person in list_of_top[:2]:
    print(person.title())