import unittest

def double(value):
    return value * 2

class DoubleTests(unittest.TestCase):
    def test_doubles_three(self):
        self.assertEqual(double(3), 6)
