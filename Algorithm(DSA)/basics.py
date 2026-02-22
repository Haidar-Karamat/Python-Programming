from time import time
initial_time = time()
for i in range(1, 1000000) :
    print(i)
final_time = time()
del_time = final_time - initial_time
print(del_time)
def find_max(arr) :
    maximam = arr[0]
    for val in arr :
        if val >  maximam :
            maximam = val
    return maximam

my_list = [12, 78, 890, 768, 12, 1111]
result = find_max(my_list)
print(result)