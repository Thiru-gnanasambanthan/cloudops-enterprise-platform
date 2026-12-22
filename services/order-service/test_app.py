import unittest
from app import get_orders_payload

class TestOrderService(unittest.TestCase):
    def test_service_name(self):
        data = get_orders_payload()
        self.assertEqual(data["service"], "order-service")

    def test_orders_not_empty(self):
        data = get_orders_payload()
        self.assertGreaterEqual(len(data["orders"]), 2)
        for order in data["orders"]:
            self.assertIn("orderId", order)
            self.assertIn("item", order)
            self.assertIn("status", order)

if __name__ == "__main__":
    unittest.main()