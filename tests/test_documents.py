import unittest
from app.services.chunking import chunk_text
from app.services.text_cleaner import clean_text
class TestDocs(unittest.TestCase):
    def test_chunk(self):
        self.assertTrue(len(chunk_text("hello world "*200)) > 1)
    def test_clean(self):
        self.assertEqual(clean_text("hello   world"), "hello world")
if __name__ == "__main__":
    unittest.main()