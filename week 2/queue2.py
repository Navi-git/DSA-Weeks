# queue workout 2: circular

class Queue:

    def __init__(self,size):
        self.queue = [None] * size
        self.front = self.rear = -1
        self.size = size

    def enqueue(self, value):
        if self.rear == self.size -1:
            print ("Queue is full")
            return
        if self.front== -1:
            self.front = 0
        self.rear+=1
        self.queue[self.rear] = value

    def dequeue(self):
        if self.rear==-1 or self.front > self.rear:
            print("Queue is Empty")
        
        removed = self.queue[self.front]
        self.front+=1
        return removed
    
    def display(self):
        if self.rear == -1 or self.front > self.rear:
            print("Queue is Empty.")
            return
        else:
            print("Queue: ",self.queue[self.front:self.rear+1])
            return

q = Queue(6)
q.dequeue()
q.display()
q.enqueue(4)
q.enqueue(56)
q.display()
q.enqueue('a')
q.display()
print(q.dequeue())
q.display()