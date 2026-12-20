import unittest, cart

class TestCart(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(cart.total([]), 0)
