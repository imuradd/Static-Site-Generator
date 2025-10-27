import unittest
from gencontent import extract_title

class TestExtractTitle(unittest.TestCase):
    def test_valid_title(self):
        md = "# Hello World\nSome content"
        self.assertEqual(extract_title(md), "Hello World")

    def test_title_with_whitespace(self):
        md = "#     Hello     "
        self.assertEqual(extract_title(md), "Hello")

    def test_no_title_raises(self):
        md = "## Subtitle\nParagraph"
        with self.assertRaises(Exception):
            extract_title(md)

if __name__ == "__main__":
    unittest.main()
