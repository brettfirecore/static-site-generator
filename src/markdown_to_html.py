from block_markdown import (
    BlockType,
    block_to_block_type,
    markdown_to_blocks,
)
from inline_markdown import text_to_textnodes
from parentnode import ParentNode
from textnode import TextNode, TextType, text_node_to_html_node

def text_to_children(text):
    # Convert inline Markdown into TextNodes
    text_nodes = text_to_textnodes(text)

    children = []

    # Convert each TextNode into an HTMLNode
    for text_node in text_nodes:
        html_node = text_node_to_html_node(text_node)
        children.append(html_node)

    return children

def paragraph_to_html_node(block):
    # Split the paragraph into individual lines
    lines = block.split("\n")

    # Join the lines together with spaces
    text = " ".join(lines)

    # Convert inline Markdown into HTMLNodes
    children = text_to_children(text)

    # Wrap the children inside a paragraph tag
    return ParentNode("p", children)

def heading_to_html_node(block):
    # Start the heading level counter
    level = 0

    # Count the leading hash characters
    for char in block:
        if char == "#":
            level += 1
        else:
            break

    # Remove the hashes and the following space
    text = block[level + 1:]

    # Convert inline Markdown into HTMLNodes
    children = text_to_children(text)

    # Dynamically create the appropriate heading tag
    return ParentNode(f"h{level}", children)

def markdown_to_html_node(markdown):
    # Split the document into individual blocks
    blocks = markdown_to_blocks(markdown)

    children = []

    # Convert each block into an HTML node
    for block in blocks:
        html_node = block_to_html_node(block)
        children.append(html_node)

    # Wrap all block nodes inside a parent div
    return ParentNode("div", children)

def block_to_html_node(block):
    # Determine the type of Markdown block
    block_type = block_to_block_type(block)

    # Select the appropriate converter
    if block_type == BlockType.PARAGRAPH:
        return paragraph_to_html_node(block)

    if block_type == BlockType.HEADING:
        return heading_to_html_node(block)

    if block_type == BlockType.CODE:
        return code_to_html_node(block)

    if block_type == BlockType.QUOTE:
        return quote_to_html_node(block)

    if block_type == BlockType.UNORDERED_LIST:
        return unordered_list_to_html_node(block)

    if block_type == BlockType.ORDERED_LIST:
        return ordered_list_to_html_node(block)

    # Handle unexpected block types
    raise ValueError(f"Unsupported block type: {block_type}")


def code_to_html_node(block):
    # Remove the opening backticks and newline
    # Remove the closing three backticks
    text = block[4:-3]

    # Preserve the original code without inline parsing
    text_node = TextNode(text, TextType.CODE)

    # Convert the TextNode into a code HTMLNode
    code_node = text_node_to_html_node(text_node)

    # Wrap the code node inside a pre element
    return ParentNode("pre", [code_node])


def quote_to_html_node(block):
    # Split the quote into individual lines
    lines = block.split("\n")

    new_lines = []

    for line in lines:
        # Remove the > character and leading whitespace
        text = line[1:].lstrip()
        new_lines.append(text)

    # Combine the lines into a single string
    text = " ".join(new_lines)

    # Convert inline Markdown into HTMLNodes
    children = text_to_children(text)

    return ParentNode("blockquote", children)


def unordered_list_to_html_node(block):
    # Split the block into individual list items
    lines = block.split("\n")

    items = []

    for line in lines:
        # Remove the dash and following space
        text = line[2:]

        # Convert inline Markdown into HTMLNodes
        children = text_to_children(text)

        # Wrap each item inside an li element
        item = ParentNode("li", children)

        items.append(item)

    # Wrap all list items inside a ul element
    return ParentNode("ul", items)


def ordered_list_to_html_node(block):
    # Split the block into individual list items
    lines = block.split("\n")

    items = []

    for line in lines:
        # Remove the number, period and space
        text = line.split(". ", 1)[1]

        # Convert inline Markdown into HTMLNodes
        children = text_to_children(text)

        # Create an individual list item
        item = ParentNode("li", children)

        items.append(item)

    # Wrap all list items inside an ordered list
    return ParentNode("ol", items)
