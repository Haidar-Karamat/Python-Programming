
def factorial(n : int) -> int:
    try:
        if n <= 1:
            return 1
        return n * factorial(n-1)
    except ValueError as e:
        print('Please enter only int type value', e)


print(factorial(7))

def area_of_circle(r, pi = 3.14):
    return pi * r**2

print(area_of_circle(7))