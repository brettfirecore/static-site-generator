import unittest

from inline_markdown import (
    extract_markdown_images,
    extract_markdown_links,
)


class TestExtractMarkdown(unittest.TestCase):

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual(
            [("image", "https://i.imgur.com/zjjcJKZ.png")],
            matches,
        )

    def test_multiple_images(self):
        matches = extract_markdown_images(
            "![rick roll](https://example.com/rick.gif) "
            "and ![obi wan](https://example.com/obi.jpeg)"
        )
        self.assertListEqual(
            [
                ("rick roll", "https://example.com/rick.gif"),
                ("obi wan", "https://example.com/obi.jpeg"),
            ],
            matches,
        )

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is a link [to boot dev](https://www.boot.dev)"
        )
        self.assertListEqual(
            [("to boot dev", "https://www.boot.dev")],
            matches,
        )

    def test_multiple_links(self):
        matches = extract_markdown_links(
            "[Boot.dev](https://www.boot.dev) "
            "and [YouTube](https://www.youtube.com)"
        )
        self.assertListEqual(
            [
                ("Boot.dev", "https://www.boot.dev"),
                ("YouTube", "https://www.youtube.com"),
            ],
            matches,
        )

    def test_links_ignore_images(self):
        matches = extract_markdown_links(
            "![image](https://example.com/image.png) "
            "[website](https://example.com)"
        )
        self.assertListEqual(
            [("website", "https://example.com")],
            matches,
        )

    def test_images_ignore_links(self):
        matches = extract_markdown_images(
            "[website](https://example.com)"
        )
        self.assertListEqual([], matches)

    def test_no_images(self):
        self.assertListEqual(
            [], extract_markdown_images("Plain text")
        )

    def test_no_links(self):
        self.assertListEqual(
            [], extract_markdown_links("Plain text")
        )

    def test_empty_text(self):
        self.assertListEqual([], extract_markdown_images(""))
        self.assertListEqual([], extract_markdown_links(""))


if __name__ == "__main__":
    unittest.main()