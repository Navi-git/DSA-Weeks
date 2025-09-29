# Insert at beginning
class Node:
    def __init__(self,data=None):
        self.data = data
        self.next = None

class SLL:
    def __init__(self):
        self.head = None

    def printlist(self):
        val = self.head
        print("Linked list: ")
        if val is not None:
            print(val.data)
            val = val.next
    
    def addAtBeginning(self,newdata):
        NewNode = Node(newdata)
        NewNode.next = self.head
        self.head = NewNode

    def insertAtPos(self,nodeatpos,newdata):
        if nodeatpos is None:
            print("The mentioned node is absent ")
            return
        
        Newnode = Node(newdata)
        Newnode.next = nodeatpos.next
        nodeatpos.next = Newnode

    def reverse(self):
        prev = None
        curr = self.head
        while (curr is not None):
            next=curr.next
            curr.next = prev
            prev = curr
            curr = next
            self.head = prev

    def search(self, x):
        count = 0

        # Initialize current to head
        current = self.head

        # loop will current not equal to None
        while current != None:
            if current.data == x:
                print("Element is found")
                count+=1
            current = current.next
        if count == 0:
            print("Element is not found in the list")

l1 = SLL()
l1.head = Node("23")
l2 = Node("12")
l3 = Node("7")
l4 = Node("14")
l5 = Node("61")

l1.head.next = l2
l2.next = l3
l3.next = l4
l4.next = l5
print("Original Linked List: ")
l1.printlist()

l1.addAtBeginning("45")
l1.insertAtPos(l1.head.next.next, "4")
print("Updated Linked List:")
l1.printlist()
l1.reverse()

print("Reversed Linked List:")
l1.printlist()
l1.search("7")
