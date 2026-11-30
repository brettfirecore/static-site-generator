import unittest

from textnode import TextNode, TextType
from inline_markdown import text_to_textnodes


class TestTextToTextNodes(unittest.TestCase):

    def test_all_types(self):
        text = (
            "This is **text** with an _italic_ word "
            "and a `code block` and an "
            "![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) "
            "and a [link](https://boot.dev)"
        )

        self.assertEqual(
            text_to_textnodes(text),
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode(
                    "obi wan image",
                    TextType.IMAGE,
                    "https://i.imgur.com/fJRm4Vk.jpeg",
                ),
                TextNode(" and a ", TextType.TEXT),
                TextNode(
                    "link",
                    TextType.LINK,
                    "https://boot.dev",
                ),
            ],
        )

    def test_plain_text(self):
        self.assertEqual(
            text_to_textnodes("Hello world"),
            [TextNode("Hello world", TextType.TEXT)],
        )

    def test_bold_only(self):
        self.assertEqual(
            text_to_textnodes("**hello**"),
            [TextNode("hello", TextType.BOLD)],
        )

    def test_italic_only(self):
        self.assertEqual(
            text_to_textnodes("_hello_"),
            [TextNode("hello", TextType.ITALIC)],
        )

    def test_code_only(self):
        self.assertEqual(
            text_to_textnodes("`print()`"),
            [TextNode("print()", TextType.CODE)],
        )

    def test_multiple_bold(self):
        self.assertEqual(
            text_to_textnodes("**hello** and **goodbye**"),
            [
                TextNode("hello", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("goodbye", TextType.BOLD),
            ],
        )


if __name__ == "__main__":
    unittest.main()
