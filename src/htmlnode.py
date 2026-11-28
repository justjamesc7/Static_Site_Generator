from __future__ import annotations


class HTMLNode:
    def __init__(
        self,
        tag:        str | None              = None,
        value:      str | None              = None,
        children:   list[HTMLNode] | None   = None,
        props:      dict[str, str] | None   = None
    ) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self) -> None:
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
