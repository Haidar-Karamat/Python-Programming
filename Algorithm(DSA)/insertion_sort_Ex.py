def insertion_sort(elements):
    for i in range(1, len(elements)):
        anchor = elements[i]
        j = i - 1
        while j >= 0 and anchor < elements[j] :
            elements[j+1] = elements[j]
            j = j - 1
        elements[j+1] = anchor

def find_median(arr):
    if not arr:
        return None
    insertion_sort(arr)
    n = len(arr)
    mid = n//2
    if n%2 == 0:
        median = (arr[mid-1] + arr[mid])//2
    else:
        median = arr[mid]
    return median


if __name__ == '__main__':
    test = [
        [16, 28, 11, 9, 19],
        [55, 44, 33, 22, 11],
        [1, 56, 78, 89, 98],
        [3],
        []
    ]
    for array in test:
        insertion_sort(array)
        print(f"Sorted array:-{array}")
        print(f"Median of array:-{find_median(array)}")


