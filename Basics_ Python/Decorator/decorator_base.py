#A decorator in Python is a function that wraps another function to add some extra functionality to it, without modifying the original function's code. It's like an upgrade that enhances the behavior of your function.


def my_decorator(func):
   def wrapper():
       print("Something is happening before the function is called.")
       func()
       print("Something is happening after the function is called.")
   return wrapper

@my_decorator
def say_hello():
   print("Hello!")

say_hello()


import time
def time_it(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(func.__name__+" took " + str((end-start)*1000) + " mil sec")
        return result
    return wrapper




@time_it
def square_num(numbers):
    num_list = []
    for number in numbers:
        num_list.append(number*number)
    return num_list

@time_it
def cube_num(numbers):
    num_list = []
    for number in numbers:
        num_list.append(number*number*number)
    return num_list


arr = range(1, 10)
out_sruare = square_num(arr)
out_cube = cube_num(arr)