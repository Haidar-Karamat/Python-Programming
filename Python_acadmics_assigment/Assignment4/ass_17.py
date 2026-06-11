def sum_of_list(lis):
    if not lis:
        return None, None
    total = 0
    for item in lis:
        total += item
    return total

print(sum_of_list([45, 10, 45]))





def fibbo(n):
    if n < 0:
        raise ValueError("Input must be non negative number")
    if n == 0:
        return 0
    elif n == 1:
        return 1
    return fibbo(n-1) + fibbo(n-2)

n = int(input("Enter the range-"))

total = 0
for i in range(n):
    val = fibbo(i)
    print(val, end=" ")
    total += val
print("\nSum of series is=", total)

