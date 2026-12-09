import unittest

from gencontent import extract_title


class TestGenContent(unittest.TestCase):
    def test_extract_title(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_extract_title_with_extra_whitespace(self):
        self.assertEqual(extract_title("#   Tolkien Fan Club   "), "Tolkien Fan Club")

    def test_extract_title_multiline_ignores_h2(self):
        md = """
## Subtitle first

Some intro text.

# Actual Page Title

More content.
"""
        self.assertEqual(extract_title(md), "Actual Page Title")

    def test_extract_title_missing_raises(self):
        with self.assertRaises(ValueError):
            extract_title("## Only an h2 heading\n\nNo h1 here.")


if __name__ == "__main__":
    unittest.main()
