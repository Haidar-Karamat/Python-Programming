from math import sqrt
import math
def square_root(n):
    return sqrt(n)
n = int(input("Enter number-"))
print(f"Square root of {n} is {square_root(n)}")

def trigo_func_val(n):
    return math.sin(n), math.cos(n), math.tan(n)

print(trigo_func_val(30))