import unittest
from src.calculate import validate_weight, calculate_shipping_fee


class TestShippingCalculator(unittest.TestCase):
    def test_large_weight_fee(self):
        base, add, total = calculate_shipping_fee(10)
        self.assertEqual((base, add, total), (5, 18, 23))

    def test_minimum_weight_fee(self):
        base, add, total = calculate_shipping_fee(1)
        self.assertEqual((base, add, total), (5, 0, 5))

    def test_additional_weight_fee(self):
        base, add, total = calculate_shipping_fee(4)
        self.assertEqual((base, add, total), (5, 6, 11))

    def test_valid_whole_number_input(self):
        self.assertEqual(validate_weight("3"), 3)

    def test_decimal_input_rejected(self):
        with self.assertRaises(ValueError):
            validate_weight("1.1")

    def test_zero_and_negative_rejected(self):
        with self.assertRaises(ValueError):
            validate_weight("0")
        with self.assertRaises(ValueError):
            validate_weight("-2")

    def test_non_numeric_input_rejected(self):
        with self.assertRaises(ValueError):
            validate_weight("abc")


if __name__ == "__main__":
    unittest.main()