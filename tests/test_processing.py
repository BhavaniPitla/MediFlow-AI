import unittest
from app.services.text_cleaner import clean_text
class TestProcessing(unittest.TestCase):
    def test_clean_not_empty(self):
        self.assertTrue(len(clean_text("  test  ")) > 0)
if __name__ == "__main__":
    unittest.main()