import unittest

from gencontent import *


class TestExtractTitle(unittest.TestCase):
    def test_markdown_with_h1(self):
        md = """
# Heading
"""
        title = extract_title(md)
        self.assertEqual("Heading", title)

    def test_markdown_no_h1(self):
        md = """
This has no heading.
"""
        with self.assertRaises(ValueError):
            extract_title(md)

    def test_markdown_no_h1_with_h2(self):
        md = """
## Heading
"""
        with self.assertRaises(ValueError):
            extract_title(md)
