#from collections import Counter
#from pathlib import Path
#try:
#    path = Path("C:\\Users\\haida\\Downloads\\Poem.txt.txt")
#    content = path.read_text()
#    words = content.split()
#    len_words = len(words)
#    
#    word_count = Counter(words)#--------------------------------------_
#    most_frequent_word = word_count.most_common(12)#--------------------)Method to find most frequents words in file using built in funct(Counter)
#    print(f"These are 12th most frequent words in 'Road not taken' poem-{most_frequent_word}")                  
#    
#
#except FileNotFoundError:
#    print("File not found, please check path!")
#except Exception as e:
#    print(f"An error occured: {e}")


from pathlib import Path
try:
    path = Path("C:\\Users\\haida\\Downloads\\Poem.txt.txt")
    content = path.read_text()
    words = content.split()
    len_words = len(words)
    words_count = {}
    
    for word in words:
        if word in words_count:
           words_count[word] += 1
        else:
            words_count[word] = 1   
    
    for _ in range(12):#The underscore _ in for _ in range(12): is used as a placeholder. It means "repeat this action 12 times," but the loop variable isn't needed or used within the loop. It's a common way to indicate that the iteration variable is not important.
        max_word = max(words_count, key=words_count.get)
        max_frequency = words_count[max_word]
        print(f"'{max_word}': {max_frequency}")
        del words_count[max_word]

    print(f"Total number of words: {len_words}")
   
except FileNotFoundError:
    print("File not found, please check path!")
except Exception as e:
    print(f"An error occured: {e}")
