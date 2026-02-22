class BinarySearchTree :
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def add_child(self, data):
        if data == self.data:
            return

        if data < self.data :
            if self.left:
                self.left.add_child(data)
            else :
                self.left = BinarySearchTree(data)
        else:
            if self.right:
                self.right.add_child(data)
            else:
                self.right = BinarySearchTree(data)

    def in_order_traversal(self) :
        elements = []
        if self.left:
            elements += self.left.in_order_traversal()

        elements.append(self.data)

        if self.right:
            elements += self.right.in_order_traversal()

        return elements

    def find_max(self):
        if self.right is None:
            return self.data
        return self.right.find_max()

    def find_mini(self):
        if self.left is None:
            return self.data
        return self.left.find_mini()

    def delete_node(self, val):
        if val < self.data:
            if self.left:
                self.left = self.left.delete_node(val)

        elif val > self.data:
            if self.right:
                self.right = self.right.delete_node(val)

        else:
            if self.left is None and self.right is None:
                return None
            if self.left is None:
                return self.right
            if self.right is None:
                return self.left
            max_value = self.left.find_max() #finding the maximum value in the left subtree when deleting a node with two children.
            self.data = max_value
            self.left = self.left.delete_node(max_value)
        return self



def build_binary_tree(elements):
    print("Building tree with these element", elements)
    root = BinarySearchTree(elements[0])
    for i in range(1, len(elements)):
        root.add_child(elements[i])
    return root

if __name__ == '__main__':
    numbers = [14, 9, 8, 78, 90, 856, 23, 45]
    numbers.append(7)
    numbers.append(4)
    numbers.append(1)
    number_tree = build_binary_tree(numbers)
    print(number_tree.find_max())
    print(number_tree.in_order_traversal())
    number_tree.delete_node(4)
    print(number_tree.in_order_traversal())


