# Trie 2

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self,word):
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            
            node = node.children[char]
        node.is_end_of_word = True

    def search(self,word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node=node.children[char]
        return node.is_end_of_word
    

    def starts_with(self,prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node=node.children[char]
        return True
    
    def display_words(self):
        def dfs(node, path, result):
            if node.is_end_of_word:
                result.append("".join(path))
            for char, child in node.children.items():
                dfs(child, path + [char], result)
        
        result = []
        dfs(self.root, [], result)
        return result
    
    def words_with_prefix(self,prefix):
        def dfs(node,path,result):
            if node.is_end_of_word:
                result.append("".join(path))
            for char, child in node.children.items():
                dfs(child, path+[char],result)

        node=self.root
        for char in prefix:
            if char not in node.children:
                return []
            node=node.children[char]
        result=[]
        dfs(node,list(prefix),result)
        return result
    
    def autocomplete(self,pre,limit=5):
        words = self.words_with_prefix(pre)
        return words[:limit]
    
    def delete(self, word):
        def delete_recursive(node, word, depth):
            if not node:
                return False
            if depth == len(word):
                if node.is_end_of_word:
                    node.is_end_of_word = False
                return len(node.children) == 0
            char = word[depth]
            if char in node.children:
                should_delete = delete_recursive(node.children[char], word, depth + 1)
                if should_delete:
                    del node.children[char]
                    return len(node.children) == 0 and not node.is_end_of_word
            return False
        delete_recursive(self.root, word, 0)
    
t = Trie()
t.insert("car")
t.insert("cart")
t.insert("carbon")
t.insert("cat")
t.insert("dog")

print("Search car:", t.search("car"))
print("Starts with 'ca':", t.starts_with('ca'))
print("All words:", t.display_words())
print("Autocomplete 'ca': ", t.autocomplete('ca', limit=3))
print("",t.delete('carbon')) 
print(t.display_words())
