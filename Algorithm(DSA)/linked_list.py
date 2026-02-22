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

    def get_length(self):
        count = 0
        itr = self.head
        while itr :
            count += 1
            itr = itr.next
        return count

    def remove_element(self, index):
        if index < 0 or index >= self.get_length():
            raise Exception("Invalid index")

        if index == 0:
            self.head = self.head.next
            return

        count = 0
        itr = self.head
        while itr:
            if count == index - 1:
                itr.next = itr.next.next
                break
            itr = itr.next
            count += 1

    def add_element(self, index, data):
        if index < 0 or index > self.get_length():
            raise Exception("invalid index")
        if index == 0:
            self.insert_at_beggning(data)
            return

        count = 0
        itr = self.head
        while itr:
            if count == index - 1:
                node = Node(data, itr.next)
                itr.next = node
                break
            itr = itr.next
            count += 1

    def insert_after_value(self, data_after, data_to_insert):
        if self.head is None:
            return
        if self.head.data == data_after:
            self.head.next = Node(data_to_insert, self.head.next)
            return
        itr = self.head
        while itr:
            if itr.data == data_after:
                itr.next = Node(data_to_insert, itr.next)
                break
            itr = itr.next

    def removed_by_value(self, data):
        if self.head is None:
            return
        if self.head.data == data:
            self.head = self.head.next
            return

        itr = self.head
        while itr.next:
            if itr.next.data == data:
                itr.next = itr.next.next
                break
            itr = itr.next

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


if __name__ == '__main__' :
    ll = Linkedlist()
    ll.insert_at_beggning(5)
    ll.insert_at_beggning(34)
    ll.insert_at_beggning(76)
    ll.insert_at_end(100)
    ll.insert_at_end(55)
    ll.insert_at_end(24)
    ll.insert_values(['m.tech', 'b.tech', 'bsc', 'bca'])
    ll.remove_element(2)
    ll.add_element(0, 'BDS')
    ll.print()
    ll.add_element(2,'MBBS')
    ll.print()
    ll.insert_values([12, 89, 90, 45])
    ll.insert_at_end(47)
    ll.print()
    print('Length', ll.get_length())
    ll.insert_values(['m.tech', 'b.tech', 'bsc', 'bca'])
    ll.print()
    ll.insert_after_value('b.tech', 'phd')
    ll.print()
    ll.removed_by_value('bca')
    ll.print()
    ll.insert_values(['m.tech', 'b.tech', 'bsc', 'bca'])
    ll = Linkedlist()
    ll.insert_values([23, 44, 786, 111, 90, 21])
    ll.print()
    ll.insert_values(['m.tech', 'b.tech', 'bsc', 'bca'])
    ll.print_backward()
    ll.remove_element(2)
    ll.print()



