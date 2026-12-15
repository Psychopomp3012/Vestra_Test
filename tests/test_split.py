import unittest

from lab.split import split_bill, split_by_weights


class SplitBillTest(unittest.TestCase):
    def test_even_split(self):
        self.assertEqual(split_bill(300, 3), [100.0, 100.0, 100.0])

    def test_shares_add_up_exactly(self):
        shares = split_bill(100, 3)
        self.assertEqual(round(sum(shares), 2), 100.0)
        self.assertEqual(shares, [33.34, 33.33, 33.33])

    def test_tip(self):
        self.assertEqual(split_bill(1000, 2, tip_percent=10), [550.0, 550.0])

    def test_refuses_nobody(self):
        with self.assertRaises(ValueError):
            split_bill(100, 0)

    def test_refuses_negative(self):
        with self.assertRaises(ValueError):
            split_bill(-1, 2)


class SplitByWeightsTest(unittest.TestCase):
    def test_weights(self):
        self.assertEqual(split_by_weights(100, [1, 1, 2]), [25.0, 25.0, 50.0])

    def test_weights_add_up(self):
        self.assertEqual(round(sum(split_by_weights(100, [1, 1, 1])), 2), 100.0)

    def test_refuses_all_zero(self):
        with self.assertRaises(ValueError):
            split_by_weights(100, [0, 0])


if __name__ == "__main__":
    unittest.main()
