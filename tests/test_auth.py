import unittest
from app.auth import hash_password, verify_password
class TestAuth(unittest.TestCase):
    def test_hash(self):
        h = hash_password("test123")
        self.assertTrue(verify_password("test123", h))
if __name__ == "__main__":
    unittest.main()