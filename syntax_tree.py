class SyntaxTreeNode:
    def __init__(self, symbol=None, left=None, right=None, position=None):
        self.symbol = symbol
        self.left = left
        self.right = right
        self.position = position

        self.nullable = False
        self.firstpos = set()
        self.lastpos = set()
