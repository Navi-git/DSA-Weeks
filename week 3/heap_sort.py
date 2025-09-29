# Heap sort using Maxheap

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

    def _heapify_up(self, index):
        parent = (index - 1) // 2
        if index > 0 and self.heap[index] > self.heap[parent]:
            self._swap(index, parent)
            self._heapify_up(parent)

    def _heapify_down(self, index):
        largest = index
        left, right = 2 * index + 1, 2 * index + 2

        if left < len(self.heap) and self.heap[left] > self.heap[largest]:
            largest = left
        if right < len(self.heap) and self.heap[right] > self.heap[largest]:
            largest = right

        if largest != index:
            self._swap(index, largest)
            self._heapify_down(largest)

    def _swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

def heap_sort(arr):
    max_heap = MaxHeap()
    for num in arr:
        max_heap.insert(num)

    sorted_arr = []
    while max_heap.heap:
        sorted_arr.insert(0, max_heap.remove())
    return sorted_arr

print("Heap sorted array: ",heap_sort([34,23,8,2,98,45,9,20,43]))