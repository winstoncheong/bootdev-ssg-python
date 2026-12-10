from enum import Enum

from inline_markdown import text_to_textnodes
from leafnode import LeafNode
from parentnode import ParentNode
from textnode import text_node_to_html_node


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    return [block.strip() for block in blocks if block.strip()]


def extract_title(markdown: str) -> str:
    for line in markdown.split("\n"):
        line = line.strip()
        if line.startswith("# "):
            return line[2:].strip()
    raise ValueError("Markdown has no h1 heading")


def block_to_block_type(block: str) -> BlockType:
    if _is_heading(block):
        return BlockType.HEADING
    if block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE
    if all(line.startswith(">") for line in block.split("\n")):
        return BlockType.QUOTE
    if all(line.startswith("- ") for line in block.split("\n")):
        return BlockType.UNORDERED_LIST
    if _is_ordered_list(block):
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH


def _is_heading(block: str) -> bool:
    hashes = len(block) - len(block.lstrip("#"))
    return 1 <= hashes <= 6 and len(block) > hashes and block[hashes] == " "


def _is_ordered_list(block: str) -> bool:
    lines = block.split("\n")
    for index, line in enumerate(lines, start=1):
        if not line.startswith(f"{index}. "):
            return False
    return True


def text_to_children(text: str) -> list:
    return [text_node_to_html_node(node) for node in text_to_textnodes(text)]


def markdown_to_html_node(markdown: str) -> ParentNode:
    children = []
    for block in markdown_to_blocks(markdown):
        block_type = block_to_block_type(block)
        if block_type == BlockType.HEADING:
            children.append(_heading_to_html_node(block))
        elif block_type == BlockType.CODE:
            children.append(_code_to_html_node(block))
        elif block_type == BlockType.QUOTE:
            children.append(_quote_to_html_node(block))
        elif block_type == BlockType.UNORDERED_LIST:
            children.append(_unordered_list_to_html_node(block))
        elif block_type == BlockType.ORDERED_LIST:
            children.append(_ordered_list_to_html_node(block))
        else:
            children.append(_paragraph_to_html_node(block))
    return ParentNode("div", children)


def _paragraph_to_html_node(block: str) -> ParentNode:
    text = " ".join(block.split("\n"))
    return ParentNode("p", text_to_children(text))


def _heading_to_html_node(block: str) -> ParentNode:
    level = len(block) - len(block.lstrip("#"))
    return ParentNode(f"h{level}", text_to_children(block[level + 1 :]))


def _code_to_html_node(block: str) -> ParentNode:
    text = block[4:-3]
    return ParentNode("pre", [LeafNode("code", text)])


def _quote_to_html_node(block: str) -> ParentNode:
    lines = [line.lstrip(">").lstrip() for line in block.split("\n")]
    return ParentNode("blockquote", text_to_children("\n".join(lines)))


def _unordered_list_to_html_node(block: str) -> ParentNode:
    items = [
        ParentNode("li", text_to_children(line[2:]))
        for line in block.split("\n")
    ]
    return ParentNode("ul", items)


def _ordered_list_to_html_node(block: str) -> ParentNode:
    items = [
        ParentNode("li", text_to_children(line.split(". ", 1)[1]))
        for line in block.split("\n")
    ]
    return ParentNode("ol", items)
