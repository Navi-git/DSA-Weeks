# General Tree implementation with all in class

class TreeNode:
    def __init__(self, data):
        self.data = data
        self.children = []

class GeneralTree:
    def __init__(self, root_data):
        self.root = TreeNode(root_data)
    
    # 1️⃣ Add child to a parent node (by reference)
    def add_child(self,parent_node,child_data):
        child_node = TreeNode(child_data)
        parent_node.children.append(child_node)
        return child_node
    
    def print_tree(self,node, level=0):
        print(' '* level *3+str(node.data))
        for child in node.children:
            self.print_tree(child,level+1)

    # 3️⃣ Search for a value (DFS)
    def search(self, node, target):
        if node.data == target:
            return True
        for child in node.children:
            if self.search(child, target):
                return True
        return False
    
    # 4️⃣ Count Total Nodes
    def count_nodes(self,node):
        count = 1
        for child in node.children:
            count+= self.count_nodes(child)
        return count
    
    # 5️⃣ Height of Tree (max depth)
    def tree_height(self,node):
        if not node.children:
            return 0
        heights = []
        for child in node.children:
            heights.append(self.tree_height(child))
        return 1 + max(heights)
    
    # 6️⃣ Level Order Traversal (BFS)
    def bfs_traversal(self):
        from collections import deque
        queue = deque()
        queue.append(self.root)
        while queue:
            current = queue.popleft()
            print(current.data, end=' ')
            for child in current.children:
                queue.append(child)
    
    # 7️⃣ Count Leaf Nodes
    def count_leaf_nodes(self,node):
        if not node.children:
            return 1
        leafs = 0
        for child in node.children:
            leafs+=self.count_leaf_nodes(child)
        return leafs
    
    def delete_subtree(self,parent_node, child_data):
        parent_node.children = [child for child in parent_node.children if child.data !=child_data]
    
# Create General Tree with root "A"
tree = GeneralTree('A')
# Adding children to root
b = tree.add_child(tree.root, 'B')
c = tree.add_child(tree.root, 'C')
# Adding children to B
d = tree.add_child(b, 'D')
e = tree.add_child(b, 'E')
# Adding child to C
f = tree.add_child(c, 'F')
# Print the tree
print("Tree Structure:")
tree.print_tree(tree.root)
# Search for a node
print("\nIs 'E' in tree?", tree.search(tree.root, 'E'))
# Count nodes
print("Total Nodes:", tree.count_nodes(tree.root))
# Count leaf nodes
print("Leaf Nodes:", tree.count_leaf_nodes(tree.root))
# Height of tree
print("Tree Height:", tree.tree_height(tree.root))

# BFS Traversal
print("Level Order Traversal:", end=" ")
tree.bfs_traversal()

# Delete subtree under B (delete E)
tree.delete_subtree(b, 'E')
print("\n\nAfter Deleting 'E':")
tree.print_tree(tree.root)
