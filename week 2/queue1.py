# Your Queue class
class Queue:
    def __init__(self, size):
        self.queue = [None] * size
        self.front = self.rear = -1
        self.size = size

    def enqueue(self, value):
        if self.rear == self.size - 1:
            print("Queue is Full")
            return
        if self.front == -1:
            self.front = 0
        self.rear += 1
        self.queue[self.rear] = value

    def dequeue(self):
        if self.front == -1 or self.front > self.rear:
            print("Queue is Empty")
            
            return
        removed = self.queue[self.front]
        self.front += 1
        return removed

    def display(self):
        if self.front == -1 or self.front > self.rear:
            print("Queue is Empty")
        else:
            print("Queue:", self.queue[self.front:self.rear + 1])

# Example usage:
q = Queue(5)

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.display()           

print("Removed:", q.dequeue())  
q.display()           

q.enqueue(40)
q.enqueue(50)
q.enqueue(60)         
q.display()           

q.enqueue(70)         

print("Removed:", q.dequeue())  
q.display()           
