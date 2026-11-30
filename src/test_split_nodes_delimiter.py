
import unittest

from textnode import TextNode, TextType
from split_nodes_delimiter import split_nodes_delimiter


class TestSplitNodesDelimiter(unittest.TestCase):
    def test_bold(self):
        node = TextNode("This is **bold** text", TextType.TEXT)

        result = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )

        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" text", TextType.TEXT),
        ]

        self.assertEqual(result, expected)

    def test_italic(self):
        node = TextNode("This is _italic_ text", TextType.TEXT)

        result = split_nodes_delimiter(
            [node], "_", TextType.ITALIC
        )

        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" text", TextType.TEXT),
        ]

        self.assertEqual(result, expected)

    def test_code(self):
        node = TextNode("This is `code` text", TextType.TEXT)

        result = split_nodes_delimiter(
            [node], "`", TextType.CODE
        )

        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("code", TextType.CODE),
            TextNode(" text", TextType.TEXT),
        ]

        self.assertEqual(result, expected)

    def test_multiple_bold(self):
        node = TextNode(
            "**first** and **second**", TextType.TEXT
        )

        result = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )

        expected = [
            TextNode("first", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("second", TextType.BOLD),
        ]

        self.assertEqual(result, expected)

    def test_non_text_node(self):
        node = TextNode("Already bold", TextType.BOLD)

        result = split_nodes_delimiter(
            [node], "_", TextType.ITALIC
        )

        self.assertEqual(result, [node])

    def test_unmatched_delimiter(self):
        node = TextNode("This is **invalid", TextType.TEXT)

        with self.assertRaises(ValueError):
            split_nodes_delimiter(
                [node], "**", TextType.BOLD
            )

    def test_successive_passes(self):
        node = TextNode(
            "A **bold** word and `code`",
            TextType.TEXT,
        )

        nodes = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )
        nodes = split_nodes_delimiter(
            nodes, "`", TextType.CODE
        )

        expected = [
            TextNode("A ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" word and ", TextType.TEXT),
            TextNode("code", TextType.CODE),
        ]

        self.assertEqual(nodes, expected)


if __name__ == "__main__":
    unittest.main()
