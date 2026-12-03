import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode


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

class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_with_no_children(self):
        with self.assertRaises(ValueError) as e:
            parent_node = ParentNode("div", children=None)
            parent_node.to_html()

        self.assertEqual(str(e.exception), "Parent node has no children.")

    def test_to_html_with_empty_children(self):
        with self.assertRaises(ValueError) as e:
            parent_node = ParentNode("div", children=[])
            parent_node.to_html()

        self.assertEqual(str(e.exception), "Parent node has no children.")
