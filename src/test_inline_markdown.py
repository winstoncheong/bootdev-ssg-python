import unittest

from inline_markdown import (
    extract_markdown_images,
    extract_markdown_links,
    split_nodes_delimiter,
)
from textnode import TextNode, TextType


class TestSplitNodesDelimiter(unittest.TestCase):
    def test_code(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        self.assertEqual(
            split_nodes_delimiter([node], "`", TextType.CODE),
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" word", TextType.TEXT),
            ],
        )

    def test_bold(self):
        node = TextNode(
            "This is text with a **bolded phrase** in the middle",
            TextType.TEXT,
        )
        self.assertEqual(
            split_nodes_delimiter([node], "**", TextType.BOLD),
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("bolded phrase", TextType.BOLD),
                TextNode(" in the middle", TextType.TEXT),
            ],
        )

    def test_italic(self):
        node = TextNode("a _word_ here", TextType.TEXT)
        self.assertEqual(
            split_nodes_delimiter([node], "_", TextType.ITALIC),
            [
                TextNode("a ", TextType.TEXT),
                TextNode("word", TextType.ITALIC),
                TextNode(" here", TextType.TEXT),
            ],
        )

    def test_multiple_delimiters(self):
        node = TextNode("**one** and **two**", TextType.TEXT)
        self.assertEqual(
            split_nodes_delimiter([node], "**", TextType.BOLD),
            [
                TextNode("one", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("two", TextType.BOLD),
            ],
        )

    def test_no_delimiter(self):
        node = TextNode("just plain text", TextType.TEXT)
        self.assertEqual(
            split_nodes_delimiter([node], "**", TextType.BOLD), [node]
        )

    def test_non_text_node_passthrough(self):
        bold = TextNode("already bold", TextType.BOLD)
        text = TextNode("plain **bold**", TextType.TEXT)
        self.assertEqual(
            split_nodes_delimiter([bold, text], "**", TextType.BOLD),
            [
                bold,
                TextNode("plain ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
            ],
        )

    def test_unclosed_delimiter(self):
        node = TextNode("**not closed", TextType.TEXT)
        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "**", TextType.BOLD)


class TestExtractMarkdown(unittest.TestCase):
    def test_extract_markdown_images(self):
        text = (
            "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) "
            "and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        )
        self.assertEqual(
            extract_markdown_images(text),
            [
                ("rick roll", "https://i.imgur.com/aKaOqIh.gif"),
                ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg"),
            ],
        )

    def test_extract_markdown_links(self):
        text = (
            "This is text with a link [to boot dev](https://www.boot.dev) "
            "and [to youtube](https://www.youtube.com/@bootdotdev)"
        )
        self.assertEqual(
            extract_markdown_links(text),
            [
                ("to boot dev", "https://www.boot.dev"),
                ("to youtube", "https://www.youtube.com/@bootdotdev"),
            ],
        )

    def test_links_ignore_images(self):
        text = "![alt](img.png) and [anchor](https://www.boot.dev)"
        self.assertEqual(extract_markdown_links(text), [("anchor", "https://www.boot.dev")])
        self.assertEqual(extract_markdown_images(text), [("alt", "img.png")])

    def test_no_matches(self):
        self.assertEqual(extract_markdown_images("plain text"), [])
        self.assertEqual(extract_markdown_links("plain text"), [])


if __name__ == "__main__":
    unittest.main()
