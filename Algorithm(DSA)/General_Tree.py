class TreeNode :
    def __init__(self, data):
        self.data = data
        self.children = []
        self.parent = None

    def add_child(self, child):
        child.parent = self
        self.children.append(child)

    def get_level(self):
        level = 0
        p = self.parent
        while p:
            level += 1
            p = p.parent
        return level

    def print_tree(self):
        spaces = '  ' * self.get_level() *2
        prefix = spaces + '|____' if self.parent else ""
        print(prefix +  self.data)
        if self.children:
            for child in self.children:
                child.print_tree()

def build_product_tree() :
    root = TreeNode('Electronics')

    laptop = TreeNode('Laptop')
    laptop.add_child(TreeNode('Legion'))
    laptop.add_child(TreeNode('MacBook'))
    laptop.add_child(TreeNode('GalaxyBook'))

    cell_phone = TreeNode('Cell_Phone')
    cell_phone.add_child(TreeNode('Samsung Galaxy'))
    cell_phone.add_child(TreeNode('IPhone'))
    cell_phone.add_child(TreeNode('Google Pixel'))

    TV = TreeNode('Tv')
    TV.add_child(TreeNode('LG'))
    TV.add_child(TreeNode('Sony Bravia'))
    TV.add_child(TreeNode('Samsung'))

    root.add_child(laptop)
    root.add_child(cell_phone)
    root.add_child(TV)
    return root


if __name__ == '__main__' :
    root = build_product_tree()
    root.print_tree()
    pass
