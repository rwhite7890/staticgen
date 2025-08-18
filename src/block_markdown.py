from enum import Enum
from htmlnode import HTMLNode
from inline_markdown import text_to_textnodes
from textnode import text_node_to_html_node, TextNode, TextType
from parentnode import ParentNode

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
        return BlockType.ULIST
    if block.startswith("1. "):
        i = 1
        for line in lines:
            if not line.startswith(f"{i}. "):
                return BlockType.PARAGRAPH
            i += 1
        return BlockType.OLIST
    return BlockType.PARAGRAPH

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    divNode = ParentNode("div",children=[])
    for block in blocks:
        block_type = block_to_block_type(block)

        if block_type == BlockType.PARAGRAPH:
            children = text_to_children(block)
            html_node = ParentNode("p",children=children)
        if block_type == BlockType.HEADING:
            # 1-6 # = h1-h6
            tag = determine_header(block)
            children = text_to_children(block)
            html_node = ParentNode(tag, children=children)
        if block_type == BlockType.QUOTE:
            children = text_to_children(block)
            html_node = ParentNode("blockquote", children=children)
        if block_type == BlockType.CODE:
            html_node = ParentNode("code")
        if block_type == BlockType.UNORDERED_LIST:
            children = text_to_children(block)
            html_node = ParentNode("ul", children=children)
        if block_type == BlockType.ORDERED_LIST:
            children = text_to_children(block)
            html_node = ParentNode("ol", children=children)
        
        if divNode.children == None:
            divNode.children = []
        divNode.children.append(html_node)
    return divNode


def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    leaf_nodes = []
    for node in text_nodes:
        leaf_nodes.append(text_node_to_html_node(node))
    return leaf_nodes


def determine_header(text):
    if text.startswith("###### "):
        return "h6"
    if text.startswith("##### "):
        return "h5"
    if text.startswith("#### "):
        return "h4"
    if text.startswith("### "):
        return "h3"
    if text.startswith("## "):
        return "h2"
    if text.startswith("# "):
        return "h1"