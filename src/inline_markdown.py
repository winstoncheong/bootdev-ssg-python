from textnode import TextNode, TextType


def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: str, text_type: TextType
) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        sections = old_node.text.split(delimiter)
        if len(sections) % 2 == 0:
            raise ValueError(
                f"Invalid markdown: unclosed delimiter {delimiter!r} "
                f"in {old_node.text!r}"
            )

        for index, section in enumerate(sections):
            if section == "":
                continue
            node_type = TextType.TEXT if index % 2 == 0 else text_type
            new_nodes.append(TextNode(section, node_type))

    return new_nodes
