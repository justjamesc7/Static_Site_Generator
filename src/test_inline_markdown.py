import unittest

from textnode import TextNode, TextType, split_nodes_delimiter


class TestSplitNodesDelimiter(unittest.TestCase):
    def test_bold_delimiter(self):
        node = TextNode(text="This **is** a TextNode.", text_type=TextType.TEXT)
        new_nodes = split_nodes_delimiter(old_nodes=[node], delimiter="**", text_type=TextType.BOLD)
        self.assertEqual(
            new_nodes[0].text,
            "This "
        )
        self.assertEqual(
            new_nodes[1].text,
            "is"
        )
        self.assertEqual(
            new_nodes[1].text_type,
            TextType.BOLD
        )
        self.assertEqual(
            new_nodes[2].text,
            " a TextNode."
        )

    def test_text_node_is_unchanged(self):
        node = TextNode(text="This is a TextNode.", text_type=TextType.TEXT)
        new_nodes = split_nodes_delimiter(old_nodes=[node], delimiter="**", text_type=TextType.BOLD)
        self.assertIs(
            node,
            new_nodes[0]
        )

    def test_non_text_node_is_unchanged(self):
        node = TextNode(text="This is a TextNode.", text_type=TextType.BOLD)
        new_nodes = split_nodes_delimiter(old_nodes=[node], delimiter="**", text_type=TextType.BOLD)
        self.assertEqual(
            node,
            new_nodes[0]
        )
