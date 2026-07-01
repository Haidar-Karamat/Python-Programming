# Simple code that add element in list and using range function


marks = [90, 87, 44, 99, 24, 89, 90, 98]
total = 0
for mark in marks:
    total = total + mark
print(total)

add = 0
for i in range(11):
    add = add + i
print(add)

expenses = [1093, 4345, 425, 675, 2543]
add = 0
for i in range(len(expenses)) :
    expense = expenses[i]
    print(f"month {i+1}, expense {expense} ")
    add += expense
print("total expense", add)