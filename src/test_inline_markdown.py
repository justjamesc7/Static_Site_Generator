import unittest

from textnode import (
    TextNode,
    TextType,
    extract_markdown_images,
    extract_markdown_links,
    split_nodes_delimiter,
    split_nodes_image,
    split_nodes_link,
    text_to_textnodes,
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


class TestSplitNodesImage(unittest.TestCase):
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_split_images_no_image(self):
        node = TextNode(
            "This is text without an image.",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual([node], new_nodes)


    def test_split_images_no_image_with_link(self):
        node = TextNode(
            "This is text without an image but with a [link](link.com).",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual([node], new_nodes)


    def test_split_images_image_and_link(self):
        node = TextNode(
            "This is text with an ![image](image.com) and a [link](link.com).",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "image.com"),
                TextNode(" and a [link](link.com).", TextType.TEXT),
            ],
            new_nodes,
        )


class TestSplitNodesLink(unittest.TestCase):
    def test_split_links(self):
        node = TextNode(
            "This is text with a [link](link.com) and another [link2](link2.com)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "link.com"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("link2", TextType.LINK, "link2.com"),
            ],
            new_nodes,
        )

    def test_split_links_no_link(self):
        node = TextNode(
            "This is text without a link.",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual([node], new_nodes)

    def test_split_links_no_link_with_image(self):
        node = TextNode(
            "This is text without a link but with an ![image](image.com).",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual([node], new_nodes)

    def test_split_images_image_and_link(self):
        node = TextNode(
            "This is text with an ![image](image.com) and a [link](link.com).",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ![image](image.com) and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "link.com"),
                TextNode(".", TextType.TEXT),
            ],
            new_nodes,
        )


class TestTextToTextNodes(unittest.TestCase):
    def test_nodes_all_types(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        nodes = text_to_textnodes(text)
        self.assertListEqual(
            nodes,
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev")
            ]
        )

    def test_plaintext(self):
        text = "This text has no special formatting."
        nodes = text_to_textnodes(text)
        self.assertListEqual(
            nodes,
            [TextNode(text, TextType.TEXT)]
        )
