import unittest
from app.agents.nodes import classify_task
class TestAgent(unittest.TestCase):
    def test_classify(self):
        s = classify_task({"question": "compare lab reports", "user_id": 1})
        self.assertEqual(s["task"], "compare_lab")
if __name__ == "__main__":
    unittest.main()