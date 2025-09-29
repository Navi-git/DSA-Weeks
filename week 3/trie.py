class TrieNode:
    def __init__(self):
        self.children = {}           # Dictionary to store child characters
        self.is_end_of_word = False  # Marks the end of a word


class Trie:
    def __init__(self):
        self.root = TrieNode()

    # Insert word
    def insert(self, word):
        node = self.root
        for char in word:
            node = node.children.setdefault(char, TrieNode())
        node.is_end_of_word = True

    # Search word
    def search(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end_of_word

    # Delete word
    def delete(self, word):
        def _delete(node, word, index):
            if index == len(word):
                if not node.is_end_of_word:
                    return False  # Word doesn't exist
                node.is_end_of_word = False
                return len(node.children) == 0  # If leaf node, delete it
            char = word[index]
            if char not in node.children:
                return False  # Word doesn't exist
            should_delete_child = _delete(node.children[char], word, index + 1)
            if should_delete_child:
                del node.children[char]
                return len(node.children) == 0 and not node.is_end_of_word
            return False

        _delete(self.root, word, 0)

    # Print all words in Trie (for demo)
    def print_all_words(self):
        def dfs(node, path):
            if node.is_end_of_word:
                print("".join(path))
            for char, child in node.children.items():
                dfs(child, path + [char])
        dfs(self.root, [])


# ▶️ Usage Demo

trie = Trie()

# Insert words
trie.insert("cat")
trie.insert("car")
trie.insert("cart")
trie.insert("dog")

print("All words after insertion:")
trie.print_all_words()

# Search tests
print("\nSearch results:")
print("cat:", trie.search("cat"))     # True
print("car:", trie.search("car"))     # True
print("cart:", trie.search("cart"))   # True
print("can:", trie.search("can"))     # False

# Delete a word
print("\nDeleting 'car'")
trie.delete("car")

print("\nAll words after deletion of 'car':")
trie.print_all_words()

print("\nSearch 'car' after deletion:", trie.search("car"))   # False
print("Search 'cart':", trie.search("cart"))                  # True (not affected)
