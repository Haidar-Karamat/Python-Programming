def remove_duplicacy(arr):
    size = len(arr)
    i = 0
    while i < size:
        j = i + 1
        while j < size:
            if arr[i] == arr[j]:
                arr.pop(j)
                size -= 1
            else:
                j += 1
        i += 1
    return shel_sort(arr)


def shel_sort(arr):

    size = len(arr)
    gap = size//2
    while gap > 0:
        for i in range(gap, size):
            anchor = arr[i]
            j = i
            while j >= gap and arr[j-gap] > anchor:
                arr[j] = arr[j-gap]
                j -= gap
            arr[j] = anchor
        gap = gap//2




if __name__ == '__main__':
    arr = [12, 3, 5, 44, 69, 3, 101, 45, 3]
    remove_duplicacy(arr)
    print(arr)