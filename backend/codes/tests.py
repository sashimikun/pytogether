from django.test import TestCase
from .trie import Trie

class TrieTests(TestCase):
    def test_insert_and_search(self):
        trie = Trie()
        trie.insert("hello")
        trie.insert("hell")
        trie.insert("helium")

        results = trie.search("hel")
        self.assertIn("hello", results)
        self.assertIn("hell", results)
        self.assertIn("helium", results)

        results = trie.search("hello")
        self.assertIn("hello", results)
        self.assertEqual(len(results), 1)

        results = trie.search("xyz")
        self.assertEqual(results, [])

    def test_empty_search(self):
        trie = Trie()
        trie.insert("word")
        results = trie.search("")
        # Assuming empty prefix matches everything
        self.assertIn("word", results)
