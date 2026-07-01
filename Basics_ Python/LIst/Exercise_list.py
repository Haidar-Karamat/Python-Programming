# 1
for value in range(1, 21):
    print(value)


for million in range(1, 1000001):
    print(million)

millions = [value for value in range(1, 10001)]
print(millions)
print(f"Sum of values:-{sum(millions)}")
print(f"minimum value:-{min(millions)}")
print(f"maximum value:-{max(millions)}")

odd_num = []
for value in range(1, 20):
    if value%2 != 0:
        odd_num.append(value)
print(odd_num)

for num in odd_num:
    print(num)


Threes = []
for value in range(3, 31):
    if value%3 == 0:
        Threes.append(value)
print(Threes)

for num in Threes:
    print(num)

Cubes = []
for value in range(1, 11):
    cube = value **2
    Cubes.append(cube)
print(Cubes)

for num in Cubes:
    print(num)


# Slicing method
Countries = ['Afghanistan', 'China', 'Kuwait', 'Russia', 'Island', 'Nepal']
for country in Countries[:3] :
    print(f"The first three item in a list {country}")

Countries.append('Japan')
print(Countries)
for country in Countries[2:5]:
    print(f"These are the middle item in a list {country}")

for country in Countries[3:-1]:
    print(f"These are the last item in a list {country}")

# method of reverse string

a = 'Haider karamat'
print(a[::-1])

