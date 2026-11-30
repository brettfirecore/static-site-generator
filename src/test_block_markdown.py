import unittest

from block_markdown import markdown_to_blocks


class TestBlockMarkdown(unittest.TestCase):

    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_empty_markdown(self):
        self.assertEqual(markdown_to_blocks(""), [])

    def test_excessive_newlines(self):
        md = "\n\nFirst block\n\n\n\nSecond block\n\n"
        self.assertEqual(
            markdown_to_blocks(md),
            ["First block", "Second block"],
        )

    def test_whitespace(self):
        md = "   First block   \n\n   Second block   "
        self.assertEqual(
            markdown_to_blocks(md),
            ["First block", "Second block"],
        )

    def test_single_block(self):
        md = "This is a single paragraph."
        self.assertEqual(markdown_to_blocks(md), [md])

    def test_preserve_single_newlines(self):
        md = "- Item one\n- Item two\n- Item three"
        self.assertEqual(markdown_to_blocks(md), [md])


if __name__ == "__main__":
    unittest.main()