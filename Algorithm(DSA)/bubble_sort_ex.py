def bubble_sort(elements, keys=None):
    if keys is not None:
        for element in elements:
            if keys in element:
                print(f"key values of elements:{element[keys]}")
            else:
                print(f"The values of element:{element}")
        size = len(elements)
        for i in range(size-1):
            swapped = False
            for j in range(size-1-i):
                if elements[j][keys] > elements[j+1][keys]:
                    elements[j], elements[j+1] = elements[j+1], elements[j]
                    swapped = True
            if not swapped:
                break
        return elements

if __name__ == '__main__':
    elements = [
        {'name': 'mona', 'transaction_amount': 1000, 'device': 'iphone-10'},
        {'name': 'dhaval', 'transaction_amount': 400, 'device': 'google pixel'},
        {'name': 'kathy', 'transaction_amount': 200, 'device': 'vivo'},
        {'name': 'aamir', 'transaction_amount': 800, 'device': 'iphone-8'}
    ]
    sorted_element_by_transaction = bubble_sort(elements,keys='transaction_amount')
    print(sorted_element_by_transaction)
    sorted_element_by_name = bubble_sort(elements,keys='name')
    print(sorted_element_by_name)
    sorted_element_by_device = bubble_sort(elements,keys='device')
    print(sorted_element_by_device)





