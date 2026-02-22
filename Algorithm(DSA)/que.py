# Work on principle FIFO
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

pq = Queue()

pq.enque({'Company':'Walmart',
          'timestamp':'23-April, 11:02Pm',
          'Price':230.34
          })
pq.enque({'Company':'Walmart',
          'timestamp':'23-April, 11:03Pm',
          'Price':231.04
          })
pq.enque({'Company':'Walmart',
          'timestamp':'23-April, 11:04Pm',
          'Price':228.1
          })
print(pq)
pq.deque()
print(pq)
print(pq.peek())
print(pq.size())