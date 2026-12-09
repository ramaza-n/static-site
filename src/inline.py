import re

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
                f"invalid markdown syntax: missing closing delimiter '{delimiter}'"
            )

        split_nodes: list[TextNode] = []
        for i, section in enumerate(sections):
            if section == "":
                continue
            if i % 2 == 0:
                split_nodes.append(TextNode(section, TextType.TEXT))
            else:
                split_nodes.append(TextNode(section, text_type))

        new_nodes.extend(split_nodes)

    return new_nodes


def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    matches = (re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text))
    return matches

def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    matches = (re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text))
    return matches
