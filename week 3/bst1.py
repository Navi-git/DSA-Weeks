# BST implementation
class BST:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
    
    def insert(self,data):
        if self.data is None:
            self.data = data
            return
        if self.data == data:
            return
        if self.data > data:
            if self.left:
                self.left.insert(data)
            else:
                self.left=BST(data)
        else:
            if self.right:
                self.right.insert(data)
            else:
                self.right=BST(data)

    def search(self,data):
        if data==self.data:
            print("node is found")
            return
        if data<self.data:
            if self.left:
                self.left.search(data)
            else:
                print("Not found.")
        else:
            if self.right:
                self.right.search(data)
            else:
                print("Not found")
    
    def preorder(self):
        print(self.data, end=",")
        if self.left:
            self.left.preorder()
        if self.right:
            self.right.preorder()

    def pre_order(self):
        return [self.data] + (self.left.pre_order() if self.left else []) + (self.right.pre_order() if self.right else [])
    
    def inorder(self):
        if self.left:
            self.left.inorder()
        print(self.data,end=",")
        if self.right:
            self.right.inorder()

    def postorder(self):
        if self.left:
            self.left.postorder()
        if self.right:
            self.right.postorder()
        print(self.data, end=",")
    
root = BST(10)
list1=[8,9,5,4,3,6,2]
for x in list1:
    root.insert(x)

print("preorder:")
root.preorder()
print("\nin order:")
root.inorder()
print("\nPost order:")
root.postorder()
print("\npre_order:",root.pre_order())
