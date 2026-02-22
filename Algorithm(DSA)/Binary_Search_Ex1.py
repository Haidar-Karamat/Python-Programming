def Binary_Search(number_list, number_to_find):
    left_index = 0
    right_index = len(number_list) - 1
    while left_index <= right_index:
        mid_index = (left_index + right_index) // 2
        mid_element = number_list[mid_index]
        if mid_element == number_to_find:
            return mid_index
        if mid_element < number_to_find:
            left_index = mid_index + 1
        else:
            right_index = mid_index - 1
    return -1


def find_same_number(numbers, number_to_find):
    index = Binary_Search(number_list, number_to_find)
    indices = [index]
    #for left index
    i= index - 1
    while i>=0:
        if numbers[i] == number_to_find:
            indices.append(i)
        else:
            break
        i = i-1
    # for right index
    i= index+1
    while i < len(numbers):
        if numbers[i] == number_to_find:
            indices.append(i)
        else:
            break
        i = i+1
    return sorted(indices)


if __name__ == '__main__' :
    number_list = [1, 4, 6, 9, 11, 15, 15, 15, 17, 21, 34, 34, 56]
    number_to_find = 15
    indices = find_same_number(number_list, number_to_find)
    print(f"Indices of same number {number_to_find} and {indices}")








