
import unittest

from htmlnode import LeafNode
from parentnode import ParentNode


class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child = LeafNode("span", "child")
        parent = ParentNode("div", [child])
        self.assertEqual(
            parent.to_html(),
            "<div><span>child</span></div>",
        )

    def test_to_html_with_grandchildren(self):
        grandchild = LeafNode("b", "grandchild")
        child = ParentNode("span", [grandchild])
        parent = ParentNode("div", [child])

        self.assertEqual(
            parent.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_multiple_children(self):
        parent = ParentNode(
            "p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
            ],
        )

        self.assertEqual(
            parent.to_html(),
            "<p><b>Bold text</b>Normal text"
            "<i>italic text</i>Normal text</p>",
        )

    def test_no_children(self):
        parent = ParentNode("div", [])
        self.assertEqual(parent.to_html(), "<div></div>")

    def test_missing_tag(self):
        parent = ParentNode(None, [])
        with self.assertRaises(ValueError):
            parent.to_html()

    def test_missing_children(self):
        parent = ParentNode("div", None)
        with self.assertRaises(ValueError):
            parent.to_html()

    def test_props(self):
        parent = ParentNode(
            "div",
            [LeafNode("p", "Hello")],
            {"class": "container"},
        )
        self.assertEqual(
            parent.to_html(),
            '<div class="container"><p>Hello</p></div>',
        )
