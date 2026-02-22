class BinarySearchTree :
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


    def add_child(self, data):
        if data == self.data :
            return

        if data < self.data : # Add data in left sub-tree
            if self.left:
                self.left.add_child(data)
            else :
                self.left = BinarySearchTree(data)


        else: # Add data in right sub-tree
            if self.right:
                self.right.add_child(data)
            else :
                self.right = BinarySearchTree(data)

    def in_order_traversal(self):
        elements = []

        # visiting left tree node
        if self.left:
            elements += self.left.in_order_traversal()

        # visiting base tree node
        elements.append(self.data)

        # visiting right tree node
        if self.right:
            elements += self.right.in_order_traversal()

        return elements

    def find_maximum(self):
        if self.right is None :
            return self.data
        return self.right.find_maximum()

    def find_minimum(self):
        if self.left is None:
            return self.data
        return self.left.find_minimum()

    def delete_node(self, val):
        if val < self.data:
            if self.left:
                self.left = self.left.delete_node(val)
        elif val > self.data:
            if self.right:
                self.right = self.right.delete_node(val)
        else :
            if self.left is None and self.right is None:
                return None
            if self.left is None:
                return self.right
            if self.right is None:
                return self.left

            mini_val = self.right.find_minimum() #find minimum value in right sub_tree when deleting node with two child
            self.data = mini_val
            self.right = self.right.delete_node(mini_val)
        return self

def build_binary_tree(elements):

    root = BinarySearchTree(elements[0])
    for i in range(1, len(elements)) :
        root.add_child(elements[i])
    return root


if __name__ == '__main__':
    numbers = [23, 45, 7, 9, 90, 23, 4, 2]
    number_tree = build_binary_tree(numbers)
    print("Initial in-order-traversal", number_tree.in_order_traversal())
    max_val = number_tree.find_maximum()
    print("find maximum value", max_val)
    number_tree.delete_node(90)
    print('delete 90 from tree', number_tree.in_order_traversal())
    number_tree.delete_node(23)
    print('delete 23 from tree', number_tree.in_order_traversal())
