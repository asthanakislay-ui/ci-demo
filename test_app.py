# this is for unittests for the app.py file

import unittest
from app import add, app, sub, mul


class TestApp(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

    def test_sub(self):
        self.assertEqual(sub(5, -2), 7)
        self.assertEqual(sub(0, 0), 0)

    def test_mul(self):
        self.assertEqual(mul(3, 4), 12)
        self.assertEqual(mul(-1, 5), -5)


if __name__ == '__main__':
    unittest.main()
