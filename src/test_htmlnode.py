import unittest

from htmlnode import HTMLNode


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
