import os
import tempfile
import unittest

from generate_page import extract_title, generate_page


class TestExtractTitle(unittest.TestCase):

    def test_simple_title(self):
        self.assertEqual(
            extract_title("# Hello"),
            "Hello",
        )

    def test_title_with_whitespace(self):
        self.assertEqual(
            extract_title("#   Hello   "),
            "Hello",
        )

    def test_multiline_markdown(self):
        markdown = "# Tolkien Fan Club\n\nA paragraph."

        self.assertEqual(
            extract_title(markdown),
            "Tolkien Fan Club",
        )

    def test_ignore_h2_heading(self):
        markdown = "## Introduction\n# Main Title"

        self.assertEqual(
            extract_title(markdown),
            "Main Title",
        )

    def test_no_h1_heading(self):
        with self.assertRaises(Exception):
            extract_title("## Introduction")

    def test_empty_markdown(self):
        with self.assertRaises(Exception):
            extract_title("")

    def test_first_h1_heading(self):
        markdown = "# First Title\n# Second Title"

        self.assertEqual(
            extract_title(markdown),
            "First Title",
        )

    def test_missing_heading_space(self):
        with self.assertRaises(Exception):
            extract_title("#Hello")

class TestGeneratePage(unittest.TestCase):

    def test_generate_page(self):
        # Create a temporary directory for testing.
        with tempfile.TemporaryDirectory() as directory:

            markdown_path = os.path.join(
                directory, "index.md"
            )

            template_path = os.path.join(
                directory, "template.html"
            )

            dest_path = os.path.join(
                directory, "public", "index.html"
            )

            # Create a sample Markdown file.
            with open(markdown_path, "w", encoding="utf-8") as file:
                file.write("# Hello\n\nWelcome to my site.")

            # Create a sample HTML template.
            with open(template_path, "w", encoding="utf-8") as file:
                file.write(
                    "<html>"
                    "<title>{{ Title }}</title>"
                    "<body>{{ Content }}</body>"
                    "</html>"
                )

            # Generate the HTML page.
            generate_page(
                markdown_path,
                template_path,
                dest_path,
            )

            # Verify the destination file exists.
            self.assertTrue(os.path.exists(dest_path))

            # Read the generated HTML.
            with open(dest_path, "r", encoding="utf-8") as file:
                html = file.read()

            # Verify that the placeholders were replaced.
            self.assertIn("<title>Hello</title>", html)
            self.assertIn("<h1>Hello</h1>", html)
            self.assertIn("<p>Welcome to my site.</p>", html)

            self.assertNotIn("{{ Title }}", html)
            self.assertNotIn("{{ Content }}", html)


class TestBasepath(unittest.TestCase):

    def check_basepath(self, basepath):
        # Create temporary files and directories.
        with tempfile.TemporaryDirectory() as directory:

            markdown_path = os.path.join(directory, "index.md")
            template_path = os.path.join(directory, "template.html")
            dest_path = os.path.join(directory, "index.html")

            # Create Markdown containing an image and links.
            with open(markdown_path, "w", encoding="utf-8") as file:
                file.write(
                    "# Hello\n\n"
                    "![Tolkien](/images/tolkien.png)\n\n"
                    "[Contact](/contact/)\n\n"
                    "[GitHub](https://github.com/)"
                )

            # Create the HTML template.
            with open(template_path, "w", encoding="utf-8") as file:
                file.write(
                    "<html>"
                    '<link href="/index.css" rel="stylesheet">'
                    "<title>{{ Title }}</title>"
                    "<body>{{ Content }}</body>"
                    "</html>"
                )

            # Generate the page using the supplied basepath.
            generate_page(
                markdown_path,
                template_path,
                dest_path,
                basepath,
            )

            # Read the generated HTML.
            with open(dest_path, "r", encoding="utf-8") as file:
                html = file.read()

            # Verify the stylesheet path.
            self.assertIn(
                f'href="{basepath}index.css"',
                html,
            )

            # Verify the image path.
            self.assertIn(
                f'src="{basepath}images/tolkien.png"',
                html,
            )

            # Verify the internal link.
            self.assertIn(
                f'href="{basepath}contact/"',
                html,
            )

            # External links should remain unchanged.
            self.assertIn(
                'href="https://github.com/"',
                html,
            )

    def test_local_basepath(self):
        self.check_basepath("/")

    def test_production_basepath(self):
        self.check_basepath("/static-site-generator/")

if __name__ == "__main__":
    unittest.main()
