import math

x, y = 4, 2
print(math.pow(x, y))

def gcd(a, b):
    while b != 0:
        temp = b
        b = a % b
        a = temp
    return a

print(gcd(48, 12))

