# MaxHeap

class MaxHeap:
    def __init__(self):
        self.heap = []

    def insert(self, val):
        self.heap.append(val)
        self._heapify_up(len(self.heap) - 1)

    def remove(self):
        if len(self.heap) == 0:
            return None
        self._swap(0, len(self.heap) - 1)
        max_val = self.heap.pop()
        self._heapify_down(0)
        return max_val

    def peek(self):
        return self.heap[0] if self.heap else None

    def _heapify_up(self, idx):
        parent = (idx - 1) // 2
        if idx > 0 and self.heap[idx] > self.heap[parent]:
            self._swap(idx, parent)
            self._heapify_up(parent)

    def _heapify_down(self, idx):
        largest = idx
        left = 2 * idx + 1
        right = 2 * idx + 2
        size = len(self.heap)

        if left < size and self.heap[left] > self.heap[largest]:
            largest = left
        if right < size and self.heap[right] > self.heap[largest]:
            largest = right
        if largest != idx:
            self._swap(idx, largest)
            self._heapify_down(largest)

    def _swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]


h = MaxHeap()
h.insert(4)
h.insert(1)
h.insert(7)
h.insert(3)

print(h.peek())     # Output: 7 (largest)
print(h.remove())   # Output: 7
print(h.peek())     # Output: 4
