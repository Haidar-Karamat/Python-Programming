#find duplicate number in a list
num = [2, 3, 45, 2, 45, 3, 6, 89, 90]
for i in range(len(num)) : # iterate every element in list
    for j in range(i+1, len(num)) : # compare every element to next their next element
        if num[i] == num[j]:
            print(f"{num[i]} is duplicate")
            break
        
        