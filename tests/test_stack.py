import unittest
from src.classes.Stack import Stack

class TestStack(unittest.TestCase):
    
    def setUp(self):
        self.stack = Stack()
        self.stack.push(1)

    # Happy trail
    def test_push_value(self):
        sample_value = 25
        result = self.stack.push(sample_value)
        self.assertEqual(result, sample_value)

    def test_pop_value(self):
        result = self.stack.pop()
        self.assertTrue(result)
        
    def test_peek_list(self):
        result = self.stack.peek()
        self.assertEqual(result, 1)
        
    def test_is_empty_list(self):
        result = self.stack.is_empty()
        self.assertFalse(result)
        
    def test_list_size(self):
        self.stack.push(5)
        self.stack.push(4)
        self.stack.push(3)
        
        result = self.stack.size()
        self.assertEqual(result, 4)
        
    def test_list_all(self):
        self.stack.push(5)
        self.stack.push(4)
        self.stack.push(3)
                
        result = self.stack.all()
        self.assertCountEqual(result, [1, 5, 4, 3])
        self.assertListEqual(result, [1, 5, 4, 3])
        
    # Bad trail
    def test_type_list(self):
        self.assertIsInstance(self.stack.all(), list)

    def test_pop_index_error(self):
        new_stack = Stack()
        with self.assertRaises(IndexError):
            new_stack.pop()
        
    def test_peek_index_error(self):
        new_stack = Stack()
        with self.assertRaises(IndexError):
            new_stack.pop()