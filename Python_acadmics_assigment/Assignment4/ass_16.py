
def find_maximum(*args):
    max_num = float('-inf')  # this method allow to assign minimum value to variable
    for item in args:
        if item > max_num:
            max_num = item
    return max_num


print(find_maximum(34, 5, 2022, 33, 89032))

def count_vowel(strng):
    vowels = ['a', 'e', 'i', 'o', 'u']
    found = set()
    count = 0
    for item in strng:
        if item.lower() in vowels:
            count += 1
            found.add(item.lower())

    if count > 0:
        print(f"In '{strng}', total vowels: {count}")
        print(f"Vowels present: {', '.join(sorted(found))}")
    else:
        print(f"In '{strng}', no vowels are present.")


count_vowel('sdapl')