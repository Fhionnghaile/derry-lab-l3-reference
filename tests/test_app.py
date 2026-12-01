import sys, unittest, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "app"))
from app import price

class PriceTests(unittest.TestCase):
    def test_total(self):
        self.assertEqual(price([{"price": 2.5, "qty": 4}, {"price": 0.1, "qty": 3}]), 10.3)
    def test_empty(self):
        self.assertEqual(price([]), 0)
    def test_negative_quantity_refused(self):
        with self.assertRaises(ValueError):
            price([{"price": 1, "qty": -1}])

if __name__ == "__main__":
    unittest.main()
