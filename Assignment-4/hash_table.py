class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(self.size)]

    def _hash(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        index = self._hash(key)
        for i, kv in enumerate(self.table[index]):
            if kv[0] == key:
                self.table[index][i] = (key, value)
                return
        self.table[index].append((key, value))

    def get(self, key):
        index = self._hash(key)
        for k, v in self.table[index]:
            if k == key:
                return v
        return None

    def delete(self, key):
        index = self._hash(key)
        for i, kv in enumerate(self.table[index]):
            if kv[0] == key:
                del self.table[index][i]
                return True
        return False

    def display(self):
        for i, bucket in enumerate(self.table):
            print(f"Bucket {i}: {bucket}")

# Demonstration logic
if __name__ == "__main__":
    ht = HashTable(5)
    ht.insert("apple", 10)
    ht.insert("banana", 20) # Potential collision demo
    print("Hash Table after insertions:")
    ht.display()
    print(f"Retrieving 'apple': {ht.get('apple')}")
    ht.delete("apple")
    print("After deleting 'apple':")
    ht.display()

    # --- Hash Table Demonstration ---
if __name__ == "__main__":
    # Create a small table to force a collision
    ht = HashTable(size=3) 
    
    # 'apple' and 'dog' might collide depending on the hash
    ht.insert("apple", "red")
    ht.insert("banana", "yellow")
    ht.insert("cherry", "dark red")
    
    print("Hash Table after insertions:")
    ht.display()
    
    # Demonstrate Retrieval
    print(f"Retrieving 'banana': {ht.get('banana')}")
    
    # Demonstrate Deletion
    print("\nDeleting 'banana'...")
    ht.delete("banana")
    
    print("Hash Table after deletion:")
    ht.display()