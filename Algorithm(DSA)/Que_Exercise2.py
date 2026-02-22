import time
import threading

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

food_order_queue = Queue()


def Place_Order(orders):
    for order in orders:
        print('Placing your order:-', order)
        food_order_queue.enque(order)
        time.sleep(0.5)
def Serve_Order():
    time.sleep(1)
    while(True):
        order = food_order_queue.deque()
        if order:
            print('Now serving order', order)
            time.sleep(2)
        else :
            break



if __name__ == '__main__':

    orders = ['pizza', 'samosa', 'pasta', 'biryani', 'burger']
    t1 = threading.Thread(target=Place_Order, args=(orders,))
    t2 = threading.Thread(target=Serve_Order)

    t1.start()
    t1.join()

    t2.start()
    t2.join()