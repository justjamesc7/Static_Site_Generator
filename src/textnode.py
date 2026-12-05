from __future__ import annotations

import re
from enum import Enum

from htmlnode import LeafNode


class TextType(Enum):
    TEXT = "plain"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"


class TextNode:
    def __init__(self, text: str, text_type: TextType, url: str | None = None) -> None:
        self.text = text
        self. text_type = text_type
        self.url = url

    def __eq__(self, other: object) -> bool:
        # Can only compare TextNodes against other TextNodes
        if not isinstance(other, TextNode):
            return False

        eq_text: bool = self.text == other.text
        eq_text_type: bool = self.text_type == other.text_type
        eq_url: bool = self.url == other.url

        return eq_text and eq_text_type and eq_url

    def __repr__(self) -> str:
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"


def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    match text_node.text_type:
        case TextType.TEXT:
            return LeafNode(tag=None, value=text_node.text)
        case TextType.BOLD:
            return LeafNode(tag="b", value=text_node.text)
        case TextType.ITALIC:
            return LeafNode(tag="i", value=text_node.text)
        case TextType.CODE:
            return LeafNode(tag="code", value=text_node.text)
        case TextType.LINK:
            return LeafNode(tag="a", value=text_node.text, props={"href": text_node.url if text_node.url is not None else ""})
        case TextType.IMAGE:
            return LeafNode(tag="img", value="", props={"src": text_node.url if text_node.url is not None else "", "alt": text_node.text})


def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for node in old_nodes:
        # Only split TEXT nodes
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        # Check if no delimiter found
        if node.text.count(delimiter) == 0:
            new_nodes.append(node)
            continue

        # Check each opening delimiter has a matching closing delimiter
        if node.text.count(delimiter) % 2 == 1:
            raise ValueError("Invalid markdown syntax. Each opening delimiter must have a matching closing delimiter.")

        split_text: list[str] = node.text.split(sep=delimiter)

        for i in range(len(split_text)):
            # No need for empty strings
            if split_text[i] == "":
                continue
            # for even values of i, text_type=TextType.TEXT
            # for odd values, text_type=text_type
            new_type: TextType = TextType.TEXT if i % 2 == 0 else text_type
            new_node: TextNode = TextNode(text=split_text[i], text_type=new_type)
            new_nodes.append(new_node)

    return new_nodes


def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    """Returns a list of tuples of all (alt text, URL) found in the markdown text."""
    markdown_alt_text_and_url_pattern: str = r"!\[(.*?)\]\((.*?)\)"
    return re.findall(markdown_alt_text_and_url_pattern, text)


def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    """Returns a list of tuples of all (link text, URL) found in the markdown text."""
    markdown_link_text_and_url_pattern: str = r"(?<!\!)\[(.*?)\]\((.*?)\)"
    return re.findall(markdown_link_text_and_url_pattern, text)
