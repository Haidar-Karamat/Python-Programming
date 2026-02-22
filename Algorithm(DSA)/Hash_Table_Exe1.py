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
    #total_sum = 0
    #for i,(date, temp) in enumerate(dict_arr.items()):
    #    if i < 10:
    #        total_sum += temp
    #    else:
    #        break
    #print(f"Total sum of first week temp:-{total_sum}C")
    #avg_temp = total_sum//7
    #print(f"Average temperature of first week:{avg_temp}F")#Ques:-1
    max_temp_date = None
    max_temp_value = float('-inf')  # initialize to a very low value

    for date, temp in dict_arr.items():
        if temp > max_temp_value:
            max_temp_value = temp
            max_temp_date = date

    print(f"Maximum Temp of days record in date {max_temp_date} is {max_temp_value}F")#Ques"-2
