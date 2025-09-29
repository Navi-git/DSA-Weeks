# Binary Tree
from collections import deque
class BinaryTreeNode:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None

    def insert(self,data):
        queue = deque([self])
        while queue:
            current = queue.popleft()
            if not current.left:
                current.left = BinaryTreeNode(data)
                return
            else:
                queue.append(current.left)
            if not current.right:
                current.right = BinaryTreeNode(data)
                return
            else:
                queue.append(current.right)
    
    def pre_order(self):
        result = [self.data]
        if self.left:
            result += self.left.pre_order()
        if self.right:
            result += self.right.pre_order()
        return result
    
    def in_order(self):
        result = []
        if self.left:
            result += self.left.in_order()
        result.append(self.data)
        if self.right:
            result += self.right.in_order()
        return result
    
    def post_order(self):
        result = []
        if self.left:
            result += self.left.post_order()
        if self.right:
            result += self.right.post_order()
        result.append(self.data)
        return result
    
    def bfs(self):
        queue = deque([self])
        result = []
        while queue:
            current = queue.popleft()
            result.append(current.data)
            if current.left:
                queue.append(current.left)
            if current.right:
                queue.append(current.right)
        return result
    
    def search(self,target):
        if self.data == target:
            return True
        found = False
        if self.left:
            found = self.left.search(target)
        if not found and self.right:
            found = self.right.search(target)
        return found
    
    def height(self):
        if not self:
            return -1
        left_height = self.left.height() if self.left else -1
        right_height = self.right.height() if self.right else -1
        return 1 + max(left_height,right_height)
    
    
