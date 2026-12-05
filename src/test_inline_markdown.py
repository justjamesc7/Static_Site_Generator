import unittest

from textnode import (
    TextNode,
    TextType,
    extract_markdown_images,
    extract_markdown_links,
    split_nodes_delimiter,
)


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


class TestExtractMarkdownImages(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_no_markdown_images(self):
        matches = extract_markdown_images(
            "This is text without an image."
        )
        self.assertListEqual([], matches)

    def test_multiple_markdown_images(self):
        matches = extract_markdown_images(
            "This text has not one ![image1](image1.com) but two ![image2](image2.com)."
        )
        self.assertListEqual([("image1", "image1.com"), ("image2", "image2.com")], matches)

    def test_image_and_link(self):
        matches = extract_markdown_images(
            "This text has an ![image](image.com) and a [link](link.com)."
        )
        self.assertListEqual([("image", "image.com")], matches)


class TestExtractMarkdownLinks(unittest.TestCase):
    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a [link](link.com)"
        )
        self.assertListEqual([("link", "link.com")], matches)

    def test_no_markdown_links(self):
        matches = extract_markdown_links(
            "This is text without a link."
        )
        self.assertListEqual([], matches)

    def test_multiple_markdown_links(self):
        matches = extract_markdown_links(
            "This text has not one [link1](link1.com) but two [link2](link2.com)."
        )
        self.assertListEqual([("link1", "link1.com"), ("link2", "link2.com")], matches)

    def test_image_and_link(self):
        matches = extract_markdown_links(
            "This text has an ![image](image.com) and a [link](link.com)."
        )
        self.assertListEqual([("link", "link.com")], matches)
