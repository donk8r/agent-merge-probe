import unittest

from pricing import discounted


class DiscountTest(unittest.TestCase):
    def test_ten_percent_off(self):
        self.assertEqual(discounted(200, 10), 180)
