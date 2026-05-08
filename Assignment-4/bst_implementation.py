class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, root, key):
        if root is None:
            return Node(key)
        if key < root.key:
            root.left = self._insert(root.left, key)
        else:
            root.right = self._insert(root.right, key)
        return root

    def search(self, key):
        return self._search(self.root, key)

    def _search(self, root, key):
        if root is None or root.key == key:
            return root
        if key < root.key:
            return self._search(root.left, key)
        return self._search(root.right, key)

    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, root, result):
        if root:
            self._inorder(root.left, result)
            result.append(root.key)
            self._inorder(root.right, result)

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, root, key):
        if root is None: return root
        if key < root.key:
            root.left = self._delete(root.left, key)
        elif key > root.key:
            root.right = self._delete(root.right, key)
        else:
            if root.left is None: return root.right
            elif root.right is None: return root.left
            temp = self._min_value_node(root.right)
            root.key = temp.key
            root.right = self._delete(root.right, temp.key)
        return root

    def _min_value_node(self, node):
        current = node
        while current.left:
            current = current.left
        return current

# --- BST Demonstration ---
if __name__ == "__main__":
    tree = BST()
    # Inserting values
    nums = [50, 30, 70, 20, 40, 60, 80]
    for n in nums:
        tree.insert(n)
    
    print("BST Inorder before deletion:", tree.inorder())
    
    # Deleting a node (e.g., 30 which has two children)
    tree.delete(30)
    print("BST Inorder after deleting 30:", tree.inorder())
    
    # Searching
    found = tree.search(70)
    print("Search for 70 found:", found.key if found else "Not Found")






