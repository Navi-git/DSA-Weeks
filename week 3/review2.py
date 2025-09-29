
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

def dfs(graph,start,visited=None):
    if visited is None:
        visited = set()
    node = start
    if node not in visited:
        print(node,end=" ")
        visited.add(node)
        for node in graph[node]:
            dfs(graph,node,visited)
            
print("DFS\n")
dfs(graph,'A')


def preorder(self):
    return [self.data] + (self.left.preorder() if self.left else []) + (self.right.preorder() if self.right else [])


def inorder(self):
    return (self.left.inorder() if self.left else []) + [self.data] + (self.right.inorder() if self.right else [])
    
def postorder(self):
    return (self.left.postorder() if self.left else []) + (self.right.postorder() if self.right else []) + [self.data]



class MaxHeap:
    def __init__(self):
        self.heap = []
        
    def insert(self,val):
        self.heap.append(val)    
        self._heapify_up(len(self.heap)-1)
        
    def _heapify_up(self,idx):
        parent = (idx-1)//2
        if idx>0 and self.heap[idx]>self.heap[parent]:
            self._swap(idx,parent)
            self._heapify_up(parent)
    
    def _swap(self,i,j):
        self.heap[i],self.heap[j] = self.heap[j],self.heap[i]

max_heap = MaxHeap()
max_heap.insert(10)
max_heap.insert(20)
max_heap.insert(5)
max_heap.insert(30)


print("Max Heap array:", max_heap.heap)




from collections import deque

class BT:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None
        
    def insert(self,data):
        queue=deque([self])
        while queue:
            current = queue.popleft()
            if not current.left:
                current.left = BT(data)
                return
            else:
                queue.append(current.left)
            if not current.right:
                current.right = BT(data)
            else:
                queue.append(current.right)
                return
                
    def height(self):
        if self is None:
            return 0
        left_h =self.left.height() if self.left else -1
        right_h = self.right.height() if self.right else -1
        
        return 1 + max(left_h,right_h)
        
        
b=BT('a')
b.insert('b')
b.insert('c')
b.insert('d')
b.insert('e')
b.insert('f')

print(f"Height of tree:", b.height())
        
        
        