# Implementation with more functionalities
class BST:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None

    def insert(self,data):
        if self.data is None:
            self.data = data
            return
        if data == self.data:
            return
        if data < self.data:
            if self.left:
                self.left.insert(data)
            else:
                self.left = BST(data)
        else:
            if self.right:
                self.right.insert(data)
            else:
                self.right = BST(data)
    
    def search(self,data):
        if data == self.data:
            print("node is found.")
            return
        if data<self.data:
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
    
    def pre_order(self):
        return [self.data] + (self.left.pre_order() if self.left else []) + (self.right.pre_order() if self.right else [])
    
    
    def in_order(self):
        return (self.left.in_order() if self.left else []) + [self.data] + (self.right.in_order() if self.right else [])
    
    def post_order(self):
        return (self.left.post_order() if self.left else []) + (self.right.post_order() if self.right else []) + [self.data]

root = BST(5)
l = [2,3,1,45,23,9,84,66]
for i in l:
    root.insert(i)

print("preorder:",root.pre_order())
# print("\npreorder: ",root.preorder())
print("\ninorder:",root.in_order())
print("\npostorder:",root.post_order())
root.search(4)
root.search(5)