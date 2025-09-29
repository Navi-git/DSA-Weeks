# Implementation with more functions

from collections import deque

class BST_Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None

    def insert(self,data):
        if self.data is None:
            self.data = data
            return
        if data==self.data:
            return
        if data>self.data:
            if self.right:
                self.right.insert(data)
            else:
                self.right = BST_Node(data)
        else:
            if self.left:
                self.left.insert(data)
            else:
                self.left = BST_Node(data)
    
    def post_order(self):
        return (self.left.post_order() if self.left else []) + (self.right.post_order() if self.right else []) + [self.data]
    
    def pre_order(self):
        return [self.data] + (self.left.pre_order() if self.left else []) + (self.right.pre_order() if self.right else [])
    
    def in_order(self):
        return (self.left.in_order() if self.left else []) + [self.data] + (self.right.in_order() if self.right else [])
    
    def search(self,data):
        if self.data==data:
            print("Node is found")
            return
        if data < self.data:
            if self.left:
                self.left.search(data)
            else:
                print("Not found.")
                return
        else:
            if self.right:
                self.right.search(data)
            else:
                print("Not found.")
                return
    
    def bfs(self):
        queue = deque([self])
        result = []
        while queue:
            node = queue.popleft()
            result.append(node.data)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        return result
    
    def find_min(self):
        return self.left.find_min() if self.left else self.data
    
    def find_max(self):
        return self.right.find_max() if self.right else self.data
    
    def delete(self,val):
        if val < self.data:
            if self.left:
                self.left = self.left.delete(val) # go left
        elif val > self.data:
            if self.right:
                self.right = self.right.delete(val) # go right
        else:
            # Node found
            if not self.left and not self.right:
                return None # Case 1: no children
            if not self.left:
                return self.right # Case 2a: only right child
            if not self.right:
                return self.left # Case 2b: only left child
            
            # Case 3: Two children
            min_val = self.right.find_min() # find min in right subtree
            self.data = min_val # replace data
            self.right = self.right.delete(min_val) # delete duplicate
        return self
    
    # def delete(self,val):
    #     if val < self.data:
    #         if self.left:
    #             self.left = self.left.delete(val)
    #     elif val > self.data:
    #         if self.right:
    #             self.right = self.right.delete(val)
    #     else:
    #         if not self.left and not self.right:
    #             return None
    #         if not self.left:
    #             return self.right
    #         if not self.right:
    #             return self.left
            
    #         min_val = self.right.find_min()
    #         self.data = min_val
    #         self.right = self.right.delete(min_val)
    #     return self

    
    