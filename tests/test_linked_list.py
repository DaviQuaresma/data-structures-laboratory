import unittest
from src.classes.LinkedList.LinkedList import LinkedList

class TestLinkedList(unittest.TestCase):
    
    def setUp(self):
        self.list = LinkedList()
        self.list.prepend("A")
        self.list.prepend("B")
        self.list.prepend("C")

    # Happy trail
    def test_prepend_value(self):
        sample_value = "D"
        self.list.prepend(sample_value)
        self.assertEqual(["D", "C", "B", "A"], self.list.to_list())
    
    def test_append_value(self):
        sample_value = "D"
        self.list.append(sample_value)
        self.assertEqual(["C", "B", "A", "D"], self.list.to_list())

    def test_insert_value(self):
        self.list.insert("D", 1)
        self.assertEqual(["C", "D", "B", "A"], self.list.to_list())
  
    def test_remove_value(self):
        self.list.remove(1)
   
    def test_find_value(self):
        result = self.list.find(1)
        self.assertEqual(result, "B")
    
    def test_size(self):
        result = self.list.size()
        self.assertEqual(result, 3)
  
    def test_to_list(self):
        result = self.list.to_list()
        self.assertIsInstance(result, list)
        
    # Bad trail