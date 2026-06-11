import random
from random import shuffle

my_list = [4, 55, 66, 201, 888]
shuffle(my_list)
print(my_list)

from random import choice, choices

print(choice([23, 11, 78, 8, 9, 90]))
print(choices([i for i in range(1, 1001)]))