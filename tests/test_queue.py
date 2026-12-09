import unittest
from src.classes.Queue import Queue

class TestQueue(unittest.TestCase):
    
    def setUp(self):
        self.queue = Queue()
        self.queue.enqueue(1)
        self.queue.enqueue(2)
        self.queue.enqueue(3)

    # Happy trail
    def test_push_value(self):
        sample_value = 25
        result = self.queue.enqueue(sample_value)
        self.assertTrue(result)

    def test_pop_value(self):
        result = self.queue.dequeue()
        self.assertEqual(result, 1)
        
    def test_peek_list(self):
        result = self.queue.front()
        self.assertEqual(result, 1)
        
    def test_is_empty_list(self):
        result = self.queue.is_empty()
        self.assertFalse(result)
        
    def test_list_size(self):
        result = self.queue.size()
        self.assertEqual(result, 3)
        
    def test_list_all(self):
        result = self.queue.all()
        self.assertCountEqual(result, [1, 2, 3])
        self.assertListEqual(result, [1, 2, 3])
        
    # Bad trail
    def test_type_list(self):
        self.assertIsInstance(self.queue.all(), list)

    def test_pop_index_error(self):
        new_queue = Queue()
        with self.assertRaises(IndexError):
            new_queue.dequeue()
        
    def test_peek_index_error(self):
        new_queue = Queue()
        with self.assertRaises(IndexError):
            new_queue.dequeue()