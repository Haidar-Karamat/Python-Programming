

def shell_sort(arr):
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
    arr = [24, 7, 90, 44, 8, 23, 101, 32, 1]
    shell_sort(arr)
    print(arr)