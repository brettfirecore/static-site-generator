import unittest

from markdown_to_html import markdown_to_html_node


class TestMarkdownToHTML(unittest.TestCase):

    # Test multiline paragraphs and inline formatting
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here
"""
        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><p>This is <b>bolded</b> paragraph "
            "text in a p tag here</p>"
            "<p>This is another paragraph with "
            "<i>italic</i> text and "
            "<code>code</code> here</p></div>",
        )

    # Test that code blocks preserve original formatting
    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><pre><code>"
            "This is text that _should_ remain\n"
            "the **same** even with inline stuff\n"
            "</code></pre></div>",
        )

    # Test all six heading levels
    def test_heading_levels(self):
        for level in range(1, 7):
            with self.subTest(level=level):
                md = "#" * level + " Heading"

                self.assertEqual(
                    markdown_to_html_node(md).to_html(),
                    f"<div><h{level}>Heading</h{level}></div>",
                )

    # Test inline formatting inside a heading
    def test_heading_inline(self):
        md = "### Hello **World**"

        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><h3>Hello <b>World</b></h3></div>",
        )

    # Test quotes with optional leading spaces
    def test_quote(self):
        md = "> Learning takes time.\n>Keep **going**."

        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><blockquote>Learning takes time. "
            "Keep <b>going</b>.</blockquote></div>",
        )

    # Test unordered lists
    def test_unordered_list(self):
        md = "- Python\n- **Go**\n- Linux"

        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><ul><li>Python</li>"
            "<li><b>Go</b></li>"
            "<li>Linux</li></ul></div>",
        )

    # Test ordered lists
    def test_ordered_list(self):
        md = "1. Python\n2. **Go**\n3. Linux"

        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><ol><li>Python</li>"
            "<li><b>Go</b></li>"
            "<li>Linux</li></ol></div>",
        )

    # Test ordered lists containing multiple-digit numbers
    def test_ordered_list_multiple_digits(self):
        md = "\n".join(
            f"{number}. Item {number}"
            for number in range(1, 12)
        )

        expected = "<div><ol>" + "".join(
            f"<li>Item {number}</li>"
            for number in range(1, 12)
        ) + "</ol></div>"

        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            expected,
        )

    # Test links and images inside a paragraph
    def test_links_and_images(self):
        md = (
            "[Python](https://python.org) "
            "![Logo](logo.png)"
        )

        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            '<div><p><a href="https://python.org">'
            'Python</a> '
            '<img src="logo.png" alt="Logo"></img>'
            '</p></div>',
        )

    # Test a complete document with all six block types
    def test_mixed_document(self):
        md = """
# Introduction

This is **important**.

> Keep learning.

- Python
- Go

1. Write code
2. Write tests

```
print("Hello")
```
"""

        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><h1>Introduction</h1>"
            "<p>This is <b>important</b>.</p>"
            "<blockquote>Keep learning.</blockquote>"
            "<ul><li>Python</li><li>Go</li></ul>"
            "<ol><li>Write code</li>"
            "<li>Write tests</li></ol>"
            '<pre><code>print("Hello")\n</code></pre>'
            "</div>",
        )


if __name__ == "__main__":
    unittest.main()
