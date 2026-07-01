def my_decorator(f):
    def helper(num):
        if type(num) == int and num >= 0:
            return f(num)
        else:
            raise Exception("Argument is not a non-negative integer or float type")
    return helper

@my_decorator
def fact(num):
    if num == 0 or num == 1:
        return 1
    return num * fact(num-1)

for i in range(0, 10):
    print(fact(i))

try:
    print(fact(-1))
except Exception as e:
    print(e)

try:
    print(fact(1.67))
except Exception as e:
    print(e)

#def fact1(num):
#    if num == 0 or num == 1:
#        return 1
#    result = 1
#    for i in range(1, num+1):
#        result *= i
#    return result
#
#print(fact1(5))
