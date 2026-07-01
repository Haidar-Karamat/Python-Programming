class TreeNode :
    def __init__(self, data):
        self.data = data
        self.children = []
        self.parent = None

    def add_child(self, child):
        child.parent = self
        self.children.append(child)

def built_product_tree() :
    root = TreeNode('Electronics')

    laptop = TreeNode('Laptop')

    cell_phone = TreeNode('Cell_Phone')

    TV = TreeNode('Tv')

    root.add_child(laptop)
    root.add_child(cell_phone)
    root.add_child(TV)
    return root


if __name__ == '__main__' :
    root = built_product_tree()
    pass
