import unittest

from calc import compute


class ComputeTests(unittest.TestCase):
    def test_supported_operators(self):
        self.assertEqual(compute("5 + 8"), 13)
        self.assertEqual(compute("5 - 8"), -3)
        self.assertEqual(compute("5 * 8"), 40)
        self.assertEqual(compute("8 / 4"), 2)

    def test_unknown_operator(self):
        self.assertIsNone(compute("5 % 2"))


if __name__ == "__main__":
    unittest.main()
