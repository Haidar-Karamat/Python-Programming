class TreeNode :
    def __init__(self, name, designation):
        self.name = name
        self.designation = designation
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

    def print_Tree(self, property_name):
        if property_name == 'both':
            value = self.name + "("+ self.designation + ")"
        elif property_name == 'name':
            value = self.name
        else:
            value = self.designation


        spaces = '  ' * self.add_level()
        prefix = spaces + '|___' if self.parent else ""
        print(prefix +value)
        if self.children:
            for child in self.children:
                child.print_Tree(property_name)



def build_management_tree() :
    ceo = TreeNode('Nilupul', '(CEO)')

    CTO = TreeNode('Chinway', '(Cto)')
    infra_head = TreeNode('Vishwa', '(Infrastructure Head)') #***This line show concept of add child to previos child
    infra_head.add_child(TreeNode('Dhaval', '(Cloud Manager)'))
    infra_head.add_child(TreeNode('Abhijeet', '(App Manager)'))
    CTO.add_child(infra_head)
    CTO.add_child(TreeNode('Aamir', '(Application Head)'))


    HR = TreeNode('Gels', '(Hr Head)')
    HR.add_child(TreeNode('Peter', '(Recruitment manager)'))
    policy_man = TreeNode('Waqas', '(Policy Manager)')
    policy_man.add_child(TreeNode('Aatar', '(lab Technician)'))
    policy_man.add_child(TreeNode('Will', '(Accountant)'))
    policy_man.add_child(TreeNode('Rohan', '(Security incharge)'))
    HR.add_child(policy_man)

    ceo.add_child(CTO)
    ceo.add_child(HR)

    return ceo



if __name__ == '__main__' :
    root_node = build_management_tree()
    root_node.print_Tree('name')
    root_node.print_Tree('both')
    root_node.print_Tree('designation')
    pass