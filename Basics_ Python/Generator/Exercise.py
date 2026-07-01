def square_num():
    result = []
    for i in range(1, 11):
        result.append(i*i)
    return result

for a in square_num():
    if a <= 100:
        print(a)
