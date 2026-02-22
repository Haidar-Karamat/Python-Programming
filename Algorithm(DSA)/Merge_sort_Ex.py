
def merge_sort(elements, keys, descending=False):
    size = len(elements)
    if size <= 1:
        return elements

    left_list = merge_sort(elements[0:size//2], keys, descending)
    right_list = merge_sort(elements[size//2:], keys, descending)
    sorted_list = merge(left_list, right_list, keys, descending)

    return sorted_list


def merge(left_list, right_list, keys, descending=False):
    merged_list = []
    if descending:
        while len(left_list) > 0 and len(right_list) > 0:
            if left_list[0][keys] >= right_list[0][keys]:
                merged_list.append(left_list.pop(0))
            else:
                merged_list.append(right_list.pop(0))
    else:
        while len(left_list) > 0 and len(right_list) > 0:
            if left_list[0][keys] <= right_list[0][keys]:
                merged_list.append(left_list.pop(0))
            else:
                merged_list.append(right_list.pop(0))

    merged_list.extend(left_list)
    merged_list.extend(right_list)
    return merged_list


if __name__ == '__main__':
    elements = [
        {'name': 'vedanth', 'age': 17, 'time_hours': 1},
        {'name': 'rajab', 'age': 12, 'time_hours': 3},
        {'name': 'vignesh', 'age': 21, 'time_hours': 2.5},
        {'name': 'chinmay', 'age': 24, 'time_hours': 1.5},
    ]
    sorted_elements = merge_sort(elements, keys='name', descending=False)
    print(sorted_elements)
