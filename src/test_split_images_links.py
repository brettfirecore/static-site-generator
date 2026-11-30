
import unittest

from textnode import TextNode, TextType
from inline_markdown import split_nodes_image, split_nodes_link


class TestSplitImagesLinks(unittest.TestCase):

    def test_split_images(self):
        node = TextNode(
            "This is ![cat](cat.png) and ![dog](dog.png)",
            TextType.TEXT,
        )

        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("cat", TextType.IMAGE, "cat.png"),
                TextNode(" and ", TextType.TEXT),
                TextNode("dog", TextType.IMAGE, "dog.png"),
            ],
            split_nodes_image([node]),
        )

    def test_split_links(self):
        node = TextNode(
            "Visit [Boot.dev](https://boot.dev) today.",
            TextType.TEXT,
        )

        self.assertListEqual(
            [
                TextNode("Visit ", TextType.TEXT),
                TextNode(
                    "Boot.dev",
                    TextType.LINK,
                    "https://boot.dev",
                ),
                TextNode(" today.", TextType.TEXT),
            ],
            split_nodes_link([node]),
        )

    def test_no_images(self):
        node = TextNode("Plain text", TextType.TEXT)

        self.assertListEqual(
            [node],
            split_nodes_image([node]),
        )

    def test_no_links(self):
        node = TextNode("Plain text", TextType.TEXT)

        self.assertListEqual(
            [node],
            split_nodes_link([node]),
        )

    def test_only_image(self):
        node = TextNode(
            "![cat](cat.png)", TextType.TEXT
        )

        self.assertListEqual(
            [TextNode("cat", TextType.IMAGE, "cat.png")],
            split_nodes_image([node]),
        )

    def test_only_link(self):
        node = TextNode(
            "[Google](https://google.com)", TextType.TEXT
        )

        self.assertListEqual(
            [
                TextNode(
                    "Google",
                    TextType.LINK,
                    "https://google.com",
                )
            ],
            split_nodes_link([node]),
        )

    def test_preserve_non_text_nodes(self):
        node = TextNode("Bold text", TextType.BOLD)

        self.assertListEqual(
            [node],
            split_nodes_image([node]),
        )

        self.assertListEqual(
            [node],
            split_nodes_link([node]),
        )

    def test_adjacent_images(self):
        node = TextNode(
            "![cat](cat.png)![dog](dog.png)",
            TextType.TEXT,
        )

        self.assertListEqual(
            [
                TextNode("cat", TextType.IMAGE, "cat.png"),
                TextNode("dog", TextType.IMAGE, "dog.png"),
            ],
            split_nodes_image([node]),
        )

    def test_adjacent_links(self):
        node = TextNode(
            "[One](one.com)[Two](two.com)",
            TextType.TEXT,
        )

        self.assertListEqual(
            [
                TextNode("One", TextType.LINK, "one.com"),
                TextNode("Two", TextType.LINK, "two.com"),
            ],
            split_nodes_link([node]),
        )

    def test_multiple_input_nodes(self):
        nodes = [
            TextNode("Bold", TextType.BOLD),
            TextNode("![cat](cat.png)", TextType.TEXT),
            TextNode("[One](one.com)", TextType.TEXT),
        ]

        result = split_nodes_link(split_nodes_image(nodes))

        self.assertListEqual(
            [
                TextNode("Bold", TextType.BOLD),
                TextNode("cat", TextType.IMAGE, "cat.png"),
                TextNode("One", TextType.LINK, "one.com"),
            ],
            result,
        )

    def test_empty_list(self):
        self.assertListEqual([], split_nodes_image([]))
        self.assertListEqual([], split_nodes_link([]))

    def test_image_is_not_link(self):
        node = TextNode(
            "![cat](cat.png)", TextType.TEXT
        )

        self.assertListEqual(
            [node],
            split_nodes_link([node]),
        )


if __name__ == "__main__":
    unittest.main()
