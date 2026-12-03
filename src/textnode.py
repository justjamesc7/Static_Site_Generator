from __future__ import annotations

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
