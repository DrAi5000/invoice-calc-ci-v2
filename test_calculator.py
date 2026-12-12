import unittest
from calculator import calculate_subtotal, apply_tax, generate_total


class TestInvoiceCalculator(unittest.TestCase):
    def setUp(self):
        self.items = [
            {"name": "Keyboard", "qty": 2, "price": 45.0},
            {"name": "Mouse", "qty": 1, "price": 25.0},
        ]

    def test_subtotal(self):
        self.assertEqual(calculate_subtotal(self.items), 115.0)

    def test_apply_tax(self):
        self.assertEqual(apply_tax(100.0, 0.1), 110.0)

    def test_invalid_tax_raises(self):
        with self.assertRaises(ValueError):
            apply_tax(100.0, -0.05)

    def test_generate_total(self):
        self.assertEqual(generate_total(self.items, 0.1), 126.5)
    def test_zero_tax(self):
        self.assertEqual(generate_total(self.items, 0.0), 115.0)

    def test_zero_tax(self)
        self.assertEqual(generate_total(self.items, 0.0), 115.0)


if __name__ == "__main__":
    unittest.main()
