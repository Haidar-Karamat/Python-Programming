# Work on principle LIFO
from collections import deque
stack = deque()
print(dir(stack))

class Stack :
    def __init__(self):
        self.container = deque()

    def push(self, value):
        self.container.append(value)

    def pop(self):
        return self.container.pop()

    def peek(self):
        return self.container[-1]

    def is_empty(self):
        return len(self.container) == 0

    def size(self):
        return len(self.container)

    def __str__(self):
        return str(list(self.container))
s = Stack()
s.push(7)
s.push(34)
s.push(45)
s.push(5678)
s.peek()
print(s)
s.pop()
s.pop()
s.pop()
s.pop()
print(s.is_empty())
print(s.peek())
print(s.size())
s.push('Haidar')
s.push('Aatif')
s.push('karar')
print(s)