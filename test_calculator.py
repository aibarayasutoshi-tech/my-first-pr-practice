import unittest

from calculator import add, subtract


class TestAdd(unittest.TestCase):
    def test_positive_numbers(self):
        self.assertEqual(add(2, 3), 5)

    def test_negative_numbers(self):
        self.assertEqual(add(-2, -3), -5)

    def test_with_zero(self):
        self.assertEqual(add(0, 5), 5)


class TestSubtract(unittest.TestCase):
    def test_positive_numbers(self):
        self.assertEqual(subtract(5, 2), 3)

    def test_negative_result(self):
        self.assertEqual(subtract(2, 5), -3)

    def test_with_zero(self):
        self.assertEqual(subtract(5, 0), 5)


if __name__ == "__main__":
    unittest.main()
