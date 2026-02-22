from pathlib import Path

class HashTable:
    def __init__(self):
        self.maxsize = 100
        self.arr = [[] for i in range(self.maxsize)]

    def get_hash(self, key):
        h = 0
        for char in key:
            h += ord(char)
        return h % self.maxsize

    def __setitem__(self, key, value):
        h = self.get_hash(key)
        found = False
        for index, element in enumerate(self.arr[h]):
            if len(element) == 2 and element[0] == key:
                self.arr[h][index] = [key,value]
                found = True
                break
        if not found:
            self.arr[h].append((key, value))

    def __getitem__(self, key):
        h = self.get_hash(key)
        for element in self.arr[h]:
            if element[0] == key:
                return element[1]

    def __delitem__(self, key):
        h = self.get_hash(key)
        for index, element in enumerate(self.arr[h]):
            if element[0] == key:
                del self.arr[h][index]

    def __contains__(self, key):
        h = self.get_hash(key)
        for element in self.arr[h]:
            if element[0] == key:
                return True
        return False

if __name__ == '__main__':
    h = HashTable()
    try:
        path = Path("C:\\Users\\haida\\Downloads\\Poem.txt.txt")
        content = path.read_text()
        words = content.split()
        len_words = len(words)

        for word in words:
            if word in h:
                h[word] += 1
            else:
                h[word] = 1

        for _ in range(17):
            max_word, max_frequency = None, 0
            for bucket in h.arr:
                for key, value in bucket:
                    if value > max_frequency:
                        max_word, max_frequency = key, value

            if max_word:
                print(f"'{max_word}': {max_frequency}")
                del h[max_word]
            else:
                break
        print(f"Total number of words: {len_words}")
    except FileNotFoundError:
        print("File not found, please check the path!")
    except Exception as e:
        print(f"An error occurred: {e}")
