import unittest
from app import get_users_payload

class TestUserService(unittest.TestCase):
    def test_service_name(self):
        data = get_users_payload()
        self.assertEqual(data["service"], "user-service")

    def test_users_not_empty(self):
        data = get_users_payload()
        self.assertGreaterEqual(len(data["users"]), 2)
        for user in data["users"]:
            self.assertIn("id", user)
            self.assertIn("name", user)
            self.assertIn("role", user)

if __name__ == "__main__":
    unittest.main()
