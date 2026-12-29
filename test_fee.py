import unittest
from fee import calculate_fee

class TestCalculateFee(unittest.TestCase):
    def test_standard_fee(self) -> None:
        self.assertEqual(calculate_fee("standard", 3), 300)

    def test_express_fee(self) -> None:
        self.assertEqual(calculate_fee("express", 2), 400)

    def test_unknown_type_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            calculate_fee("overnight", 1)

    def test_zero_quantity_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            calculate_fee("standard", 0)

if __name__ == "__main__":
    unittest.main()
