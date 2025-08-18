import unittest

from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        node = HTMLNode(props={
            "href": "https://www.google.com",
            "target": "_blank",
            })
        self.assertEqual(node.props_to_html(), ' href="https://www.google.com" target="_blank"')
    
    def test_eq(self):
        node = HTMLNode(props={
            "href": "https://www.google.com",
            "target": "_blank",
            })
        node2 = HTMLNode(props={
            "href": "https://www.google.com",
            "target": "_blank",
            })
        self.assertEqual(node, node2)
    
    def test_no_children_or_props(self):
         node = HTMLNode(tag="h1", value="Title")
         self.assertEqual(node.children, None)
         self.assertEqual(node.props, None)
         self.assertEqual(node.tag, "h1")
         self.assertEqual(node.value, "Title")

if __name__ == "__main__":
    unittest.main()