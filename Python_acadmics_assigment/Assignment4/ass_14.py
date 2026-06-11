#1
def addition(a, b):
    return a+b

#2
def odd_even(*args):
    for item in args:
        if item%2==0:
            print(f"{item} is even")
        else:
            print(f"{item} is odd")

print("Addition",addition(3, 5))
odd_even(3, 4, 7, 808)