def palindrome(str):
    if str == str[::-1]:
        print(f"{str} is palindrome")
    else:
        print(f"{str} is not palindrome")

palindrome('mam')