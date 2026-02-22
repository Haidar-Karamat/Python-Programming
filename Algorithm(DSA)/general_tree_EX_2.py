class TreeNode :
    def __init__(self, place_name):
        self.place_name = place_name
        self.children = []
        self.parent = None

    def add_child(self, child):

        child.parent = self
        self.children.append(child)

    def add_level(self):
        level = 0
        p = self.parent
        while p:
            level += 1
            p = p.parent
        return level

    def print_global_tree(self, give_level):
        if self.add_level() > give_level:
            return

        spaces = '  ' * self.add_level() * 3
        prefix = spaces + '|___' if self.parent else ""
        print(prefix + self.place_name)
        if self.children:
            for child in self.children:
                child.print_global_tree(give_level)


def build_world_tree() :
    world = TreeNode('Global')

    india = TreeNode('India')
    india_state1 = TreeNode('Gujarat')
    india_state1.add_child(TreeNode('Ahmedabad'))
    india_state1.add_child(TreeNode('Baroda'))

    india_state2 = TreeNode('Karnataka')
    india_state2.add_child(TreeNode('Bengaluru'))
    india_state2.add_child(TreeNode('Mysore'))

    india.add_child(india_state1)
    india.add_child(india_state2)

    usa = TreeNode('USA')
    usa_state1 = TreeNode('New Jersey')
    usa_state1.add_child(TreeNode('Princeton'))
    usa_state1.add_child(TreeNode('Trenton'))

    usa_state2 = TreeNode('California')
    usa_state2.add_child(TreeNode('San Fransisco'))
    usa_state2.add_child(TreeNode('Mountain veiw'))
    usa_state2.add_child(TreeNode('Palo Alto'))

    usa.add_child(usa_state1)
    usa.add_child(usa_state2)

    world.add_child(india)
    world.add_child(usa)
    return world


if __name__ == '__main__' :
    root_node = build_world_tree()
    root_node.print_global_tree(1)
    pass









