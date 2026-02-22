Expense = [2200, 2350, 2600, 2130, 2190]
EX_dollar_feb_jan = Expense[1] - Expense[0]
print(f"Spent extra ${EX_dollar_feb_jan} in feb compare to jan") 
total_quater = Expense[0]+Expense[1]+Expense[2]
print(f"Spent Toatl ${total_quater} in first three month")
print("Did you spent $2000 in month", 2000 in Expense)
Expense.append(1980)
print(Expense)

Expense[3] = Expense[3] - 200
print(Expense)

def length(heros) :
    if not heros :
        return 0
    else:
        return 1 + length(heros[1:])
heros = ['spider man', 'thor', 'hulk', 'iron man', 'captain america']
count_len = length(heros)
print(count_len)

heros = ['spider man', 'thor', 'hulk', 'iron man', 'captain america']
heros.append('black panther')
print(heros)
heros.remove('black panther')
print(heros)
heros.insert(3, 'black panther')
print(heros)
heros[1:3] = ['doctor strange']
print(heros)
print(dir(heros))
heros.sort()
print(heros)

def odd_num_list() :
    try :
        max_number = int(input("Enter the number:-"))
        if max_number < 1 :
            print("Please enter positive number")
            return 
        odd_num = [num for num in range(1, max_number + 1)] 
        


        if max_number % 2 != 0 :
            return odd_num
    except ValueError:
        print("Invalid number please try again")

result = odd_num_list()
print(result)


max_num = int(input("Enter max number:-"))
odd_num_list = []
for num in range(1, max_num + 1) :
    if num % 2 != 0 :
        odd_num_list.append(num)
print(odd_num_list)        
        
    
       

def binary_search(arr, item) :
    low = 0
    high = len(arr) - 1
    while True :
        mid = (low + high) // 2
        guess = arr[mid]
        if guess == item :
            return mid
        elif guess > item :
            high = mid - 1
        else :
            low = mid + 1

my_list = [12, 78, 489, 9, 9990] 
print(binary_search(my_list, 9990))           



       
def find_mini(arr) :
    lowest = arr[0]
    for val in arr :
        if val < lowest :
            lowest = val
        return lowest

my_list = [34, 89, 78, 90, 12]
result = find_mini(my_list)
print(result)        

def find_max(arr) :
    maximam = arr[0]
    for val in arr :
        if val >  maximam :
            maximam = val
        return maximam

my_list = [12, 78, 890, 768, 12, 1111]
result = find_max(my_list)
print(result)        

list = [12, 45, 1, 8, 4]
print(sum(list))

def count(arr) :
    if not arr :
        return 0
    else :
        return 1 + count(arr[1:])

my_list = [12, 78, 90, 56.9, 3]
result = count(my_list)
print(result)    

