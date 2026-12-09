import re
from enum import Enum

from htmlnode import *
from textnode import TextNode, TextType, text_node_to_html_node, text_to_textnodes


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    stripped_blocks = [b.strip() for b in blocks]
    non_empty_stripped_blocks = [b for b in stripped_blocks if b != ""]

    return non_empty_stripped_blocks


def block_to_block_type(block: str) -> BlockType:
    # Heading
    if re.match(r"#{1,6} ", block):
        return BlockType.HEADING

    # Code
    if block[0:4] == "```\n" and block[-3:] == "```":
        return BlockType.CODE

    # Used for Quotes, Unordered Lists, Ordered Lists
    lines = block.split("\n")

    # Quote
    is_quote = True
    for line in lines:
        if line[0] == ">":
            continue
        else:
            is_quote = False
            break
    if is_quote:
        return BlockType.QUOTE

    # Unordered List
    is_unordered_list = True
    for line in lines:
        if line[0:2] == "- ":
            continue
        else:
            is_unordered_list = False
    if is_unordered_list:
        return BlockType.UNORDERED_LIST

    # Ordered List
    is_ordered_list = True
    ordered_list_counter = 1
    for i in range(len(lines)):
        if lines[i][0:3] == f"{ordered_list_counter}. ":
            ordered_list_counter += 1
            continue
        else:
            is_ordered_list = False
    if is_ordered_list:
        return BlockType.ORDERED_LIST

    # Paragraph
    return BlockType.PARAGRAPH


def text_to_children(text: str) -> list[LeafNode]:
    text_nodes = text_to_textnodes(text)
    html_nodes = [text_node_to_html_node(node) for node in text_nodes]
    return html_nodes


def markdown_to_html_node(markdown:str) -> HTMLNode:
    children_nodes = []
    blocks = markdown_to_blocks(markdown)
    for block in blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.PARAGRAPH:
            text = block.replace("\n", " ")
            node = ParentNode(
                tag="p",
                children=text_to_children(text)
            )
            children_nodes.append(node)
        elif block_type == BlockType.HEADING:
            heading_level: int = block.split(" ", maxsplit=1)[0].count("#")
            heading_prefix = "#" * heading_level + " "
            text = block[len(heading_prefix):]
            tag = f"h{heading_level}"
            node = ParentNode(
                tag=tag,
                children=text_to_children(text)
            )
            children_nodes.append(node)
        elif block_type == BlockType.QUOTE:
            quote_prefix = ">"
            prefix_space = " "
            lines = block.split("\n")
            fixed_lines = [line.removeprefix(quote_prefix).removeprefix(prefix_space) for line in lines]
            text = " ".join(fixed_lines)
            tag = "blockquote"
            node = ParentNode(
                tag=tag,
                children=text_to_children(text)
            )
            children_nodes.append(node)
        elif block_type == BlockType.UNORDERED_LIST:
            list_prefix = "- "
            lines = block.split("\n")
            fixed_lines = [line.removeprefix(list_prefix) for line in lines]
            children = [ParentNode(
                tag="li",
                children=text_to_children(line)
            ) for line in fixed_lines
            ]
            node = ParentNode(
                tag="ul",
                children=children
            )
            children_nodes.append(node)
        elif block_type == BlockType.ORDERED_LIST:
            lines = block.split("\n")
            fixed_lines = [line.split(" ", maxsplit=1)[1] for line in lines]
            children = [ParentNode(
                tag="li",
                children=text_to_children(line)
            ) for line in fixed_lines
            ]
            node = ParentNode(
                tag="ol",
                children=children
            )
            children_nodes.append(node)
        elif block_type == BlockType.CODE:
            code_prefix = "```\n"
            code_suffix = "```"
            fixed_block = block.removeprefix(code_prefix).removesuffix(code_suffix)
            text_node = TextNode(
                text=fixed_block,
                text_type=TextType.CODE
            )
            code_node = text_node_to_html_node(text_node)
            node = ParentNode(
                tag="pre",
                children=[code_node]
            )
            children_nodes.append(node)
        else:
            raise ValueError("Cannot handle block of this type.")

    return ParentNode("div", children_nodes)
