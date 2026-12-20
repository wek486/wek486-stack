import unittest, cart

class TestCart(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(cart.total([]), 0)

    def test_equal_prices_count_separately(self):
        self.assertEqual(cart.total([10, 10, 5]), 25)
