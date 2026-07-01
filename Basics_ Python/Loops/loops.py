
for n in range(11) :
    if n%2 == 0:
        continue
    else:
        print(f"the square of number {n}:-", n*n)


for i in range(1,6):
    s = ''
    for j in range(i):
        s += "&"
    print(s)

    
Pizzas = ["Panner pizza", "Chese pizza", "Beef pizza", "Chicken pizza"]
for pizza in Pizzas :
    print(pizza)
    print(f"I like pepperoni in {pizza}")
print(f"I really love {pizza}")    

Animals = ["Wolf", "Dog", "Horse", "Eagle"]
for animal in Animals:
    print(animal)
    print(f"A {animal} would be a great pet")
print(f"Any of these {animal} would be a great pet")    


odd_numbers = list(range(1, 13, 2))
print(odd_numbers)

Squares = []
for value in range(1, 11):
    square = value ** 2
    Squares.append(square)
print(Squares)    

Cube = [value ** 3 for value in range(1, 11)] # list comprehensions
print(Cube)


for value in range(1, 21):
    print(value)

number =  list(range(1, 1000001))
print(number)
min_number = min(list(range(1, 1000001)))
print(min_number)
max_number = max(list(range(1, 1000001)))
print(max_number)

Odd_number = list(range(1, 21, 2))
for num in Odd_number:
    print(num)


Three_mul = list(range(3, 31))
for num in Three_mul:
    print(num*3)

L_a = ["jjshfj", "jkjsfh", "kdkis", "iaidks", "usfgy", "wbhsg"]
for a in L_a[-3:] :
    print(a)

    




