import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

import chat_with_codebase as m
class T(unittest.TestCase):
    def test_finds_line(self):
        code = m.CodeChat()
        code.add("score", "app.py", 12, "Score a document against the query.")
        code.add("save", "db.py", 3, "Write a row.")
        hit = code.ask("Where do we score a document?")
        self.assertEqual(hit["path"], "app.py")
        self.assertEqual(hit["line"], 12)
    def test_duplicate(self):
        code = m.CodeChat()
        code.add("score", "app.py", 1, "Score things.")
        with self.assertRaises(ValueError):
            code.add("score", "app.py", 2, "Score again.")
    def test_miss(self):
        code = m.CodeChat(); code.add("save", "db.py", 1, "Write a row.")
        with self.assertRaises(LookupError):
            code.ask("kubernetes ingress")
