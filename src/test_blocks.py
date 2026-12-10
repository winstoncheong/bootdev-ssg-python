import unittest

from blocks import (
    BlockType,
    block_to_block_type,
    markdown_to_blocks,
    markdown_to_html_node,
    extract_title,
)


class TestMarkdownToBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        self.assertEqual(
            markdown_to_blocks(md),
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\n"
                "This is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_excessive_newlines_and_whitespace(self):
        md = "  # Heading  \n\n\n\n  paragraph  \n   "
        self.assertEqual(
            markdown_to_blocks(md), ["# Heading", "paragraph"]
        )

    def test_empty_input(self):
        self.assertEqual(markdown_to_blocks(""), [])
        self.assertEqual(markdown_to_blocks("\n\n  \n"), [])


class TestBlockToBlockType(unittest.TestCase):
    def test_heading(self):
        for level in range(1, 7):
            with self.subTest(level=level):
                self.assertEqual(
                    block_to_block_type("#" * level + " Heading"),
                    BlockType.HEADING,
                )

    def test_seven_hashes_is_paragraph(self):
        self.assertEqual(
            block_to_block_type("####### not a heading"),
            BlockType.PARAGRAPH,
        )

    def test_heading_requires_space(self):
        self.assertEqual(
            block_to_block_type("#Heading"), BlockType.PARAGRAPH
        )

    def test_code(self):
        self.assertEqual(
            block_to_block_type("```\nprint('hi')\n```"), BlockType.CODE
        )

    def test_unclosed_code_is_paragraph(self):
        self.assertEqual(
            block_to_block_type("```\nprint('hi')"), BlockType.PARAGRAPH
        )

    def test_quote(self):
        self.assertEqual(
            block_to_block_type("> quote\n>second line"), BlockType.QUOTE
        )

    def test_partial_quote_is_paragraph(self):
        self.assertEqual(
            block_to_block_type("> quote\nnot a quote"),
            BlockType.PARAGRAPH,
        )

    def test_unordered_list(self):
        self.assertEqual(
            block_to_block_type("- one\n- two"), BlockType.UNORDERED_LIST
        )

    def test_unordered_list_requires_space(self):
        self.assertEqual(
            block_to_block_type("-one\n-two"), BlockType.PARAGRAPH
        )

    def test_ordered_list(self):
        self.assertEqual(
            block_to_block_type("1. one\n2. two\n3. three"),
            BlockType.ORDERED_LIST,
        )

    def test_ordered_list_must_start_at_one(self):
        self.assertEqual(
            block_to_block_type("2. two\n3. three"), BlockType.PARAGRAPH
        )

    def test_ordered_list_must_increment(self):
        self.assertEqual(
            block_to_block_type("1. one\n3. three"), BlockType.PARAGRAPH
        )

    def test_paragraph(self):
        self.assertEqual(
            block_to_block_type("just a paragraph"), BlockType.PARAGRAPH
        )


class TestMarkdownToHTMLNode(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p>"
            "<p>This is another paragraph with <i>italic</i> text and "
            "<code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><pre><code>This is text that _should_ remain\n"
            "the **same** even with inline stuff\n</code></pre></div>",
        )

    def test_heading(self):
        self.assertEqual(
            markdown_to_html_node("# Hello").to_html(),
            "<div><h1>Hello</h1></div>",
        )
        self.assertEqual(
            markdown_to_html_node("### Hello").to_html(),
            "<div><h3>Hello</h3></div>",
        )

    def test_quote(self):
        self.assertEqual(
            markdown_to_html_node("> quote\n>another line").to_html(),
            "<div><blockquote>quote\nanother line</blockquote></div>",
        )

    def test_unordered_list(self):
        self.assertEqual(
            markdown_to_html_node("- one\n- two").to_html(),
            "<div><ul><li>one</li><li>two</li></ul></div>",
        )

    def test_ordered_list(self):
        self.assertEqual(
            markdown_to_html_node("1. one\n2. two").to_html(),
            "<div><ol><li>one</li><li>two</li></ol></div>",
        )


class TestExtractTitle(unittest.TestCase):
    def test_extract_title(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_extract_title_strips_whitespace(self):
        self.assertEqual(extract_title("  #   Hello World  "), "Hello World")

    def test_extract_title_ignores_deeper_headings(self):
        self.assertEqual(
            extract_title("## Subtitle\n# Real Title"), "Real Title"
        )

    def test_extract_title_missing(self):
        with self.assertRaises(ValueError):
            extract_title("no heading here")


if __name__ == "__main__":
    unittest.main()
