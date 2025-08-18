from htmlnode import HTMLNode

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag=tag, children=children, props=props)

    def to_html(self):
        if self.tag == None:
            raise ValueError("missing tag")
        if self.children == None:
            raise ValueError("missing children")
        
        htmlString = f"<{self.tag}{self.props_to_html()}>"
        for node in self.children:
            htmlString += node.to_html()
        
        htmlString += f"</{self.tag}>"
        return htmlString