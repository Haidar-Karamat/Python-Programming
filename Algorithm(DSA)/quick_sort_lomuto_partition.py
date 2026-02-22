def swap(a, b, arr):
    if a != b:
        tmp = arr[a]
        arr[a] = arr[b]
        arr[b] = tmp

def partition(elements, start, end):

    p_index = start
    pivot = elements[end]

    for i in range(start, end):
        if elements[i] <= pivot:
            swap(i, p_index, elements)
            p_index += 1

    swap(p_index, end, elements)
    return p_index

def quick_sort(elements, start, end):
    if start < end:
        p_index = partition(elements, start, end)
        quick_sort(elements, start, p_index - 1) #left side parttition
        quick_sort(elements, p_index + 1, end)#right side partition


if __name__ == '__main__':
    elements = [11, 9, 29, 7, 2, 15, 28]
    quick_sort(elements, 0, len(elements) - 1)
    print(f"sorted array: {elements}")








