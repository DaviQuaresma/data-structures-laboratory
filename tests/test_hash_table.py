import unittest
from src.classes.HashTable import HashTable

class TestHashTable(unittest.TestCase):
    
    def setUp(self):
        self.hash = HashTable()
        self.hash.insert("1", "A")
        self.hash.insert("2", "B")
        self.hash.insert("3", "C")

    # Happy trail
    def test_insert_value(self):
        key = "4"
        value = "D"
        self.hash.insert(key, value)
        self.assertEqual(["4", "1", "2", "3"], self.hash.keys())
        self.assertEqual(["D", "A", "B", "C"], self.hash.values())
  
    def test_get_value(self):
        key = "1"
        result = self.hash.get(key)
        self.assertEqual(result, "A")

    def test_contains_value(self):
        result = self.hash.contains("1")
        self.assertTrue(result, True)
  
    def test_keys(self):
        result = self.hash.keys()
        self.assertEqual(result, ["1", "2", "3"])

    def test_values(self):
        result = self.hash.values()
        self.assertEqual(result, ["A", "B", "C"])
   
    def test_delete_value(self):
        key = "1"
        result = self.hash.delete(key)
        self.assertTrue(result, True)