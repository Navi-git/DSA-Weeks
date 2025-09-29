# General tree implementation: workout 1

class TreeNode:
    def __init__(self,data):
        self.data = data            # Data of the node
        self.children = []          # List of children nodes
        self. parent = None         # Parent node

    # Method to add child node to current node
    def add_node(self,data):
        data.parent = self          # Set the parent of the child node as the current node
        self.children.append(data)  # Add the child node to the children list of the current node

    # Method to get level of current node
    def get_level(self):
        level = 0 
        p  = self.parent            # start from parent of current node
        while p:
            level +=1
            p = p.parent            # Move to the parent's parent 
        return level                # Return the level(depth) of the currnet node
    
    def print_tree(self):
        space = " "*self.get_level()*3  # Indentaiton based on the level of node
        prefix = space + "|__" if self.parent else ""   # Add prefix to show hierarchy
        print(prefix + self.data)   # print data of current node
        for child in self.children: # Recursively print the children nodes
            child.print_tree()      # Print each child's tree

company = TreeNode("Nade")
tree = TreeNode("ceo")
tree.add_node(TreeNode("Anandi"))

cto = TreeNode("cto")
cto.add_node(TreeNode("Ami"))

mg = TreeNode("Manager")
mg.add_node(TreeNode("san"))

company.add_node(tree)
company.add_node(cto)
company.add_node(mg)

company.print_tree()