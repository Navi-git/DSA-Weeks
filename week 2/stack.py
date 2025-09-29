# Stack implementation using list as array
stack = []
def push(item):
    return stack.append(item)
def pop():
    if not stack:
        return "Underflow"
    return stack.pop()
def peek():
    if not stack:
        return "Empty"
    return stack[-1]
def isEmpty():
    return len(stack)==0
def size():
    return len(stack)

push("A")
push("B")
push("C")
print("Stack: ",stack)

print("Pop item: ", pop())
print("Peek: ", peek())
print("Is empty: ", isEmpty())
print("Size: ", size())
print("Stack: ",stack)
