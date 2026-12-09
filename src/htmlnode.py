from __future__ import annotations


class HTMLNode:
    def __init__(
        self,
        tag:      str | None              = None,
        value:    str | None              = None,
        children: list[HTMLNode] | list[ParentNode] | list[LeafNode] | None   = None,
        props:    dict[str, str] | None   = None
    ) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self) -> str:
        # To be overwritten by child classes
        raise NotImplementedError

    def props_to_html(self) -> str:
        html_output = ''
        if not self.props:
            return html_output
        for prop in self.props:
            formatted_prop_string = f' {prop}=\"{self.props[prop]}\"'
            html_output += formatted_prop_string
        return html_output

    def __repr__(self) -> str:
        return f'Tag: {self.tag},\n\nValue: {self.value},\n\nChildren: {self.children},\n\nProps: {self.props}'


class LeafNode(HTMLNode):
    def __init__(
        self,
        tag:   str | None,
        value: str | None,
        props: dict[str, str] | None   = None
    ) -> None:
        super().__init__(tag=tag, value=value, children=None, props=props)

    def to_html(self) -> str:
        if self.value is None:
            raise ValueError("Leaf node has no value.")
        if self.tag is None:
            return self.value
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self) -> str:
        return f'Tag: {self.tag},\n\nValue: {self.value},\n\nProps: {self.props}'


class ParentNode(HTMLNode):
    def __init__(
        self,
        tag:      str | None,
        children: list[HTMLNode] | list[ParentNode] | list[LeafNode] | None,
        props:    dict[str, str] | None   = None
    ) -> None:
        super().__init__(tag=tag, value=None, children=children, props=props)

    def to_html(self) -> str:
        if self.tag is None:
            raise ValueError("Parent node has no tag.")
        if not self.children:
            raise ValueError("Parent node has no children.")

        start = f"<{self.tag}{self.props_to_html()}>"
        end = f"</{self.tag}>"

        for child in self.children:
            start += child.to_html()

        return start + end
