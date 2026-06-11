def len_of_list(lis):
    if not lis:
        return None, None
    count = 0
    for item in lis:
        count += 1
    return count

print(len_of_list([45, 10, 45]))


def count_words(sentence):
    words = sentence.split()
    if sentence.strip():
        return len(words)
    else:
        return 0

print(count_words("fhh hak kdk "))
