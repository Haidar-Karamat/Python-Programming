from collections import deque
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

    def reverse(self):
        return list(reversed(self.container))

    def __str__(self):
        return str(list(self.container))

def reverse_num(num):
    reverse = 0
    while num != 0:
        digit = num % 10
        reverse = reverse * 10 + digit
        num //= 10
    return reverse

def reverse_string(str):
    return str[::-1]

def reverse_str(s):
    stack = Stack()
    for char in s:
        stack.push(char)

    rstr = ''
    while stack.size() != 0:
        rstr += stack.pop()
    return  rstr

def is_balcance_paranthesis(expression):
    stack = Stack()

    matching_paranthesis = {')':'(', ']':'[', '}':'{'}
    for char in expression:
        if char in '([{':
            stack.push(char)
        elif char in ')]}':
            if stack.is_empty() or stack.peek() != matching_paranthesis[char]:
                return False
            stack.pop()
    return stack.is_empty()









if __name__ == '__main__' :
    s = Stack()
    s.push("Karar")
    s.push('Yahaya')
    s.push('Ali')
    print(s)
    print(s.reverse())
    s.pop()
    s.pop()
    s.pop()
    print(s)
    s.push(23457)
    print(reverse_num(7866))
    s.pop()
    print(reverse_string('We will conquere COVI-19'))
    print(reverse_str('We will conquere COVI-19'))
    s.push('Haidaar')
    print(s)
    print(reverse_str('We will conquere COVI-19'))
    print(s.peek())
    expr = '{[(Hiadar)]}'
    print(is_balcance_paranthesis(expr))
    expr = '{[(haiduh])}'
    print(is_balcance_paranthesis(expr))