# sum of n numbers(n+n-1+n-2--)
def sum(n):
    if n == 0:
        return 0
    return n + sum(n-1)

if __name__ == '__main__':
    print(sum(2))

#fibonaci series
#0-1-1-2-3-5-8-13--
#0-1-2-3-4-5-6-7--

def fib(n):
    if n==0 or n==1:
        return n
    return fib(n-1) + fib(n-2)

if __name__ == '__main__':
    print(fib(6))

def fact(n):
    if n==0 or n==1:
        return 1
    return n * fact(n-1)

if __name__ == '__main__':
    print(fact(5))


def sum_list(num_list):
    if len(num_list) == 1:
        return num_list[0]

    return num_list[0] + sum_list(num_list[1:])

def collatz(number):
    print(f"{ number }" , end=' ')
    if number == 1:
        return number
    elif number%2 == 0:
        return collatz(number // 2)
    else:
        return collatz(3 * number + 1)

n = int(input("Enter the integer:-"))
collatz(n)

if __name__ == '__main__':
    print(sum_list([12, 4, 6, 8, 80]))