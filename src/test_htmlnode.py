import unittest

from htmlnode import HTMLNode, LeafNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html_none(self):
        node = HTMLNode()
        default_html = node.props_to_html()
        self.assertEqual(default_html, '')

    def test_props_to_html_one_prop(self):
        prop = {"test": "test_result"}
        node = HTMLNode(props=prop)
        html = node.props_to_html()
        expected = " test=\"test_result\""
        self.assertEqual(html, expected)

    def test_props_to_html_two_props(self):
        two_props = {
            "test1": "result1",
            "test2": "result2"
        }
        node = HTMLNode(props=two_props)
        html = node.props_to_html()
        expected = " test1=\"result1\" test2=\"result2\""
        self.assertEqual(html, expected)


class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_none(self):
        node = LeafNode(tag=None, value="test")
        html = node.to_html()
        self.assertEqual(html, "test")

    def test_leaf_to_html_one_prop(self):
        prop = {"test": "test_result"}
        node = LeafNode(tag="a", value="click", props=prop)
        html = node.to_html()
        expected = "<a test=\"test_result\">click</a>"
        self.assertEqual(html, expected)

    def test_leaf_to_html_two_props(self):
        two_props = {
            "test1": "result1",
            "test2": "result2"
        }
        node = LeafNode(tag="p", value="click", props=two_props)
        html = node.to_html()
        expected = "<p test1=\"result1\" test2=\"result2\">click</p>"
        self.assertEqual(html, expected)
