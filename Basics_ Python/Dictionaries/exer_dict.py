person = {
   'f_name':'ali',
   'l_name':'hamza',
   'age':23,
   'city':'berrut'
}
print(person)
#
favorite_number = {
   'hamza':23,
   'ali':1,
   'zubair':5,
   'yahiya':7,
   'ismail':100
}
for name, number in favorite_number.items():
   print(f"{name}'s favorite number is {number}")

knowledge_this_chapter = {
   'dictionaries' : 'Collection of data in keys / values pair.',
   'keys' : 'initial value assign in dict',
   'values' : 'final value assign in dict',
   'looping': ' In dict to print keys/values pair separately',
   'simple_modify' : 'In dict modification is very easy'
}
for keys, val in knowledge_this_chapter.items():
   print(f"{keys}==derive==>{val}")


def cel_to_frah(n):
   cel = int(n)
   frah = 9/5*(cel) + 32
   return frah

print(cel_to_frah(37))
print(cel_to_frah(25))

import time
def linear_search(number_list, number_to_find):
    for i in range(len(number_list)) :
        if number_list[i] == number_to_find:
            return i
    return -1


def binary_search(number_list, number_to_find):
    left_index = 0
    right_index = len(number_list) - 1
    while left_index <= right_index:
        mid_index = (left_index+right_index)//2
        mid_element = number_list[mid_index]
        if mid_element == number_to_find:
            return mid_index
        if mid_element < number_to_find:
            left_index = mid_index + 1
        else :
            right_index = mid_index - 1
    return -1

if __name__ == '__main__' :
    arr = [num for num in range(1, 100000001)]
    start_time = time.time() 
    result = linear_search(arr, 51410012)
    end_time = time.time()
    execution_time = end_time - start_time
    print(f"Time taken:{execution_time}")

