#Implementation
class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [None]*size

    def _hash(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        idx = self._hash(key)
        while self.table[idx] is not None:
            if self.table[idx][0] == key:
                break
            idx = (idx + 1) % self.size
        self.table[idx] = (key, value)

    def get(self, key):
        idx = self._hash(key)
        while self.table[idx] is not None:
            if self.table[idx][0] == key:
                return self.table[idx][1]
            idx = (idx + 1) % self.size
        return None

# Usage
ht = HashTable(10)
ht.insert("apple", 3)
print(ht.get("apple"))

