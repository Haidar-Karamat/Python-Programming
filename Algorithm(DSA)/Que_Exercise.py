

from collections import deque

class Queue:
    def __init__(self):
        self.queue = deque()

    def enque(self, value):
        self.queue.appendleft(value)

    def deque(self):
        return self.queue.pop()

    def peek(self):
        return self.queue[-1]

    def is_empty(self):
        return len(self.queue) == 0

    def size(self):
        return len(self.queue)

    def __str__(self):
        return str(list(self.queue))

    def decimal_to_binary(self, num):
        binary = ''
        while num > 0:
            binary = str(num % 2) + binary
            num = num //2
        return binary

    def convert_element_to_binary(self):
        binary_queue = []
        for element in self.queue :
            binary_queue.append(f"{element}:{self.decimal_to_binary(element)}")
        return binary_queue




if __name__ == '__main__':

    pq = Queue()
    for i in range(1, 11) :
        pq.enque(i)
    print(f"{pq} binary conversion is  {pq.convert_element_to_binary()} ")
    for num in pq.convert_element_to_binary():
        print(num)


