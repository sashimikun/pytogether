
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False
        self.value = None

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        self.is_end_of_word = True
        node.value = word

    def search(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]
        return self._find_all_words(node, prefix)

    def _find_all_words(self, node, current_prefix):
        results = []
        if node.value:
            results.append(node.value)

        for char, child_node in node.children.items():
            results.extend(self._find_all_words(child_node, current_prefix + char))

        return results
