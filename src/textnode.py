from __future__ import annotations

from enum import Enum


class TextType(Enum):
    PLAIN = "plain"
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
