# Stack: Implementation using class
class Stack:
    def __init__(self):
        self.stack = []

    def push(self,item):
        return self.stack.append(item)

    def pop(self):
        if len(self.stack)==0:
            return "Underflow"
        return self.stack.pop()

    def peek(self):
        if len(self.stack)==0:
            return "Empty"
        return self.stack[-1]
    
    def isEmpty(self):
        return len(self.stack)==0
    
    def size(self):
        return len(self.stack)
    
my_stack = Stack()
print("Stack: ", my_stack.stack)
my_stack.push(1)
my_stack.push(5)
my_stack.push(6)
my_stack.push(2)

print("Stack: ",my_stack.stack)
print("Pop: ",my_stack.pop())
print("Peek: ",my_stack.peek())
print("Is empty: ",my_stack.isEmpty())
print("Size: ",my_stack.size())
    