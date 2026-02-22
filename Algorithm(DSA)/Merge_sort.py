

#A efficient version of merge sort is available in codebisics vedio i chose this because it simple to understand
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr)//2
    left_index = arr[:mid]
    right_index = arr[mid:]

    left = merge_sort(left_index)
    right = merge_sort(right_index)
    return merge_two_sorted_arr(left, right)



def merge_two_sorted_arr(a, b):
    sorted_list = []
    len_a = len(a)
    len_b = len(b)
    i = j = 0
    while i < len_a and j < len_b:
        if a[i] <= b[j] :
            sorted_list.append(a[i])
            i += 1
        else:
            sorted_list.append(b[j])
            j += 1
    while i < len_a:
        sorted_list.append(a[i])
        i += 1

    while j < len_b:
        sorted_list.append(b[j])
        j += 1
    return sorted_list


if __name__ == '__main__' :
    list = [
        [24, 7, 90, 44, 8, 23, 101, 32, 1],
        [],
        [3],
        [23, 14, 8, 5],
        [12, 66, 89, 90]
    ]
    for arr in list:
        print(merge_sort(arr))
