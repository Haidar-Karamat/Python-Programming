class HashTable:
    def __init__(self):
        self.maxsize = 10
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
        for element in self.arr[h] :
            if element[0] == key:
                return element[1]

    def __delitem__(self, key):
        h = self.get_hash(key)
        for index, element in enumerate(self.arr[h]):
            if element[0] == key:
                del self.arr[h][index]





if __name__ == '__main__':
    h = HashTable()
    hash_val = h.get_hash('march 9')
    h['march 13'] = 56
    h['march 19'] = 28
    h['december 9'] = 19
    h['march 6'] = 23
    h['march 17'] = 908

    print(h.arr)
    print(h['march 19'])