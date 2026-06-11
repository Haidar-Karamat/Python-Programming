def foctorial(n):
    try:
        if n < 0:
            raise ValueError("Negative number are not allow")
        elif n == 1 or n==0:
            return 1
        else:
            return n * foctorial(n-1)
    except ValueError as e:
        print("Number can't be less than zero:", e)


def is_prime(n):
    if n <= 1:
        raise ValueError("n must be greater than one")
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

print(is_prime(4))