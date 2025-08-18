from enum import Enum
from htmlnode import HTMLNode
from inline_markdown import text_to_textnodes
from textnode import text_node_to_html_node, TextNode, TextType
from parentnode import ParentNode
from leafnode import LeafNode

class  BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    QUOTE = "quote"
    CODE = "code"
    UNORDERED_LIST = "unorderer_list"
    ORDERED_LIST = "ordered_list"

def markdown_to_blocks(text):
    blocks = text.split("\n\n")
    final_blocks = []
    for block in blocks:
        new_block  = block.strip()
        if new_block != "":
            final_blocks.append(new_block)
    return final_blocks

def block_to_block_type(block):
    lines = block.split("\n")

    if block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    if len(lines) > 1 and lines[0].startswith("```") and lines[-1].startswith("```"):
        return BlockType.CODE
    if block.startswith(">"):
        for line in lines:
            if not line.startswith(">"):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE
    if block.startswith("- "):
        for line in lines:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH
        return BlockType.UNORDERED_LIST
    if block.startswith("1. "):
        i = 1
        for line in lines:
            if not line.startswith(f"{i}. "):
                return BlockType.PARAGRAPH
            i += 1
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    divNode = ParentNode("div",children=[])
    for block in blocks:
        block_type = block_to_block_type(block)

        if block_type == BlockType.PARAGRAPH:
            html_node = paragraph_to_html_node(block)
        if block_type == BlockType.HEADING:
            html_node = header_to_html_node(block)
        if block_type == BlockType.QUOTE:
            html_node = blockquote_to_html_node(block)
        if block_type == BlockType.CODE:
            html_node = code_to_html_node(block)
        if block_type == BlockType.UNORDERED_LIST:
            html_node = ulist_to_html_node(block)
        if block_type == BlockType.ORDERED_LIST:
            html_node = olist_to_html_node(block)
        if divNode.children == None:
            divNode.children = []
        divNode.children.append(html_node)
        # print(divNode.to_html())
    return divNode


def olist_to_html_node(block):
    lines = block.split("\n")
    items = []
    for line in lines:
        text = line[3:]
        children = text_to_children(text)
        items.append(ParentNode("li", children))
    return ParentNode("ol", items)

def ulist_to_html_node(block):
    lines = block.split("\n")
    items = []
    for line in lines:
        text = line[2:]
        children = text_to_children(text)
        items.append(ParentNode("li", children))
    return ParentNode("ul", items)

def header_to_html_node(block):
    level = 0
    for char in block:
        if char == "#":
            level += 1
        else:
            break
    if level + 1 >= len(block):
        raise ValueError(f"Invalid heading level: {level}")
    text = block[level + 1 :]
    children = text_to_children(text)
    return ParentNode(f"h{level}", children)

def blockquote_to_html_node(block):
    block = block.replace("> ", "")
    lines = block.split("\n")
    blockquote = " ".join(lines)
    children = text_to_children(blockquote)
    return ParentNode("blockquote",children)


def paragraph_to_html_node(block):
    lines = block.split("\n")
    paragraph = " ".join(lines)
    children = text_to_children(paragraph)
    return ParentNode("p", children)

def code_to_html_node(block):
    block = block.replace("```\n", "")
    block = block.replace("```", "")
    text_node = TextNode(block, TextType.CODE)
    html = text_node_to_html_node(text_node)

    return ParentNode("pre", [html])

def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    leaf_nodes = []
    for node in text_nodes:
        leaf_nodes.append(text_node_to_html_node(node))
    return leaf_nodes


