import csv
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
    try:
        path = Path('nyc_weather.csv')
        with path.open() as csvfile:
            reader = csv.reader(csvfile)
            next(reader)
            for date, temp in reader:
                h[date] = int(temp)
    except FileNotFoundError:
        print("File not found, please check path again!")

    print(h.arr)
    dict_arr = {key: temp for bucket in h.arr for key, temp in bucket}
    print(dict_arr)
    key_9 = 'Jan 9'
    key_4 = 'Jan 4'
    print(f"The temp in date of {key_9} is {dict_arr['Jan 9']}F")#Ques 1
    print(f"The temp in date of {key_4} is {dict_arr['Jan 4']}F")#Ques 2