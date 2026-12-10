import unittest

from textnode import TextNode, TextType, text_node_to_html_node


class TestTextNodeToHTMLNode(unittest.TestCase):
    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertIsNone(html_node.tag)
        self.assertEqual(html_node.value, "This is a text node")
        self.assertEqual(html_node.to_html(), "This is a text node")

    def test_bold(self):
        node = TextNode("bold", TextType.BOLD)
        self.assertEqual(
            text_node_to_html_node(node).to_html(), "<b>bold</b>"
        )

    def test_italic(self):
        node = TextNode("italic", TextType.ITALIC)
        self.assertEqual(
            text_node_to_html_node(node).to_html(), "<i>italic</i>"
        )

    def test_code(self):
        node = TextNode("code", TextType.CODE)
        self.assertEqual(
            text_node_to_html_node(node).to_html(), "<code>code</code>"
        )

    def test_link(self):
        node = TextNode("Boot.dev", TextType.LINK, "https://www.boot.dev")
        html_node = text_node_to_html_node(node)
        self.assertEqual(
            html_node.to_html(),
            '<a href="https://www.boot.dev">Boot.dev</a>',
        )

    def test_image(self):
        node = TextNode("A logo", TextType.IMAGE, "https://www.boot.dev/logo.png")
        html_node = text_node_to_html_node(node)
        self.assertEqual(
            html_node.to_html(),
            '<img src="https://www.boot.dev/logo.png" alt="A logo"></img>',
        )

    def test_invalid_type(self):
        node = TextNode("oops", "not-a-type", "url")
        with self.assertRaises(ValueError):
            text_node_to_html_node(node)


if __name__ == "__main__":
    unittest.main()
