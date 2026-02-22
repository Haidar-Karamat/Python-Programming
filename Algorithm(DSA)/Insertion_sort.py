def insertion_sort(elements) :
    for i in range(1, len(elements)):
        anchor = elements[i]
        j = i -1
        while j>=0 and anchor<elements[j]:
            elements[j+1] = elements[j]
            j = j - 1
        elements[j+1] = anchor

if __name__ == '__main__' :
    test = [
        [16, 28, 11, 9, 19],
        [55, 44, 33, 22, 11],
        [1, 56, 78, 89, 98],
        [3],
        []
    ]
    for element in test:
        insertion_sort(element)
        print(element)