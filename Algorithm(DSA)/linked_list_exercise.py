class Node :
    def __init__(self, data=None, next=None, prev=None):
        self.data = data
        self.next = next
        self.prev = prev


class Linkedlist :
    def __init__(self):
        self.head = None

    def insert_at_beggning(self, data):
        node = Node(data, self.head)
        if self.head:
            self.head.prev = node
        self.head = node

    def print(self):
        if self.head is None:
            print('Linked List is empty')
            return

        itr = self.head
        llstr = ''
        while itr:
            llstr += str(itr.data) + '--->'
            itr = itr.next

        print(llstr)

    def insert_at_end(self, data):
        if self.head is None :
            self.head = Node(data, None)
            return
        itr = self.head
        while itr.next:
            itr = itr.next

        new_node = Node(data, None, itr)
        itr.next = new_node

    def insert_values(self, data_list):
        self.head = None
        for data in data_list :
            self.insert_at_end(data)

    def print_backward(self):
        if self.head is None:
            print("Linked list is empty")
            return

        last_node = self.get_last_node()
        itr = last_node
        llstr = ''
        while itr:
            llstr += str(itr.data) + '-->'
            itr = itr.prev
        print("Link list in reverse: ", llstr)

    def get_last_node(self):
        itr = self.head
        while itr.next:
            itr = itr.next

        return itr

if __name__ == '__main__':
    ll = Linkedlist()
    ll.insert_values([23, 4565, 4, 56])
    ll.print_backward()