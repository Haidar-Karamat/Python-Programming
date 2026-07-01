

def get_cube_num(number):
   cube_list = []
   for n in number:
       cube_list.append(n*n*n)
   return cube_list

number = [2, 3, 4, 5, 6]
cube = get_cube_num(number)
print(cube)

number = [2, 3, 4, 5, 6, 2]
for i in range(len(number)):
   for j in range(i+1, len(number)):
       if number[i] == number[j]:
           print(number[i])
           break
import time
import random
start_time = time.time()
random_number = [random.randint(1, 100001)for _ in range(1, 100001)]
sorted_number = sorted(random_number)
end_time = time.time()
elapsed_time = end_time-start_time
print(sorted_number)
print(f"these are the total time taken  {elapsed_time} in second")

import time
import random

def time_it(func):
    def wrapper(*args, **kwargs):
        # start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(func.__name__ + "took:-" +str((end-start)*1000) + 'mili second')
        return result
    return wrapper
@time_it
def bubble_sort(numbers):
    size = len(numbers)
    for i in range(size-1):
        swapped = False
        for j in range(size-1-i):
            if numbers[j] > numbers[j+1]:
                numbers[j], numbers[j+1] = numbers[j+1], numbers[j]
                swapped = True
        if not swapped:
            break


if __name__ == '__main__':
    random_number = [random.randint(1, 10001)for _ in range(1, 10001)]
    out = bubble_sort(random_number)
    print(out)

