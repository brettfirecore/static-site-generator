import os

from pathlib import Path
from markdown_to_html import markdown_to_html_node


def extract_title(markdown):
    # Examine each line in the Markdown document.
    for line in markdown.splitlines():
        line = line.strip()

        # Find the H1 heading.
        if line.startswith("# "):
            return line[2:].strip()

    raise Exception("No H1 header found")


def generate_page(
    from_path,
    template_path,
    dest_path,
    basepath="/",
):
    # Display the page generation progress.
    print(
        f"Generating page from {from_path} "
        f"to {dest_path} using {template_path}"
    )

    # Read the Markdown source file.
    with open(from_path, "r", encoding="utf-8") as file:
        markdown = file.read()

    # Read the HTML template file.
    with open(template_path, "r", encoding="utf-8") as file:
        template = file.read()

    # Convert Markdown into an HTMLNode tree.
    html_node = markdown_to_html_node(markdown)

    # Convert the HTMLNode tree into an HTML string.
    html = html_node.to_html()

    # Extract the H1 heading for the page title.
    title = extract_title(markdown)

    # Replace the placeholders in the template.
    full_html = template.replace("{{ Title }}", title)
    full_html = full_html.replace("{{ Content }}", html)

    # Update absolute links with the selected basepath.
    full_html = full_html.replace(
        'href="/',
        f'href="{basepath}',
    )

    # Update image and other resource paths.
    full_html = full_html.replace(
        'src="/',
        f'src="{basepath}',
    )

    # Determine the destination directory.
    dest_dir = os.path.dirname(dest_path)

    # Create the destination directory if necessary.
    if dest_dir:
        os.makedirs(dest_dir, exist_ok=True)

    # Write the completed HTML page.
    with open(dest_path, "w", encoding="utf-8") as file:
        file.write(full_html)


def generate_pages_recursive(
    dir_path_content,
    template_path,
    dest_dir_path,
    basepath="/",
):
    # Create the destination directory if it doesn't exist.
    os.makedirs(dest_dir_path, exist_ok=True)

    # Loop through every entry in the content directory.
    for entry in os.listdir(dir_path_content):

        # Construct the source and destination paths.
        source_path = os.path.join(dir_path_content, entry)
        dest_path = os.path.join(dest_dir_path, entry)

        # Recursively explore subdirectories.
        if os.path.isdir(source_path):
            generate_pages_recursive(
                source_path,
                template_path,
                dest_path,
                basepath,
            )

        # Convert Markdown files into HTML.
        elif os.path.isfile(source_path) and entry.endswith(".md"):

            # Replace the .md extension with .html.
            dest_path = str(Path(dest_path).with_suffix(".html"))

            # Generate the page using the selected basepath.
            generate_page(
                source_path,
                template_path,
                dest_path,
                basepath,
            )
            