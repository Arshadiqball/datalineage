import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import datalineage

class DataLineageTests(unittest.TestCase):
    def test_row_keeps_source_range_and_license(self):
        item = datalineage.row("notes.md", 0, 12, "MIT", "hello world.")
        self.assertEqual(item["source"], "notes.md")
        self.assertEqual(item["license"], "MIT")
        self.assertEqual((item["start"], item["end"]), (0, 12))

    def test_reversed_range_rejected(self):
        with self.assertRaises(ValueError):
            datalineage.row("notes.md", 4, 4, "MIT", "text")

    def test_blank_license_rejected(self):
        with self.assertRaises(ValueError):
            datalineage.row("notes.md", 0, 2, " ", "text")

    def test_negative_start_rejected(self):
        with self.assertRaises(ValueError):
            datalineage.row("notes.md", -1, 2, "MIT", "text")

if __name__ == "__main__":
    unittest.main()
